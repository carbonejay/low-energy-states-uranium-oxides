"""Recompute UO2 restart results from deposited VASP outputs and screening matrices.

Requires Python 3.10+ and NumPy. No cluster connection or VASP installation.
"""
from pathlib import Path
import argparse
import csv
import hashlib
import json
import re
import tarfile
from decimal import Decimal
import numpy as np

NUMBER = r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[Ee][+-]?\d+)?"
ENERGY_TOL = 1e-4
MATRIX_TOL = 1e-3
EXPECTED_SPINS = {"AFM": "+--+", "FERRI": "+++-", "FM": "++++"}

def last_match(pattern, text):
    matches = list(re.finditer(pattern, text, re.MULTILINE))
    if not matches:
        raise ValueError(f"Missing output field matching {pattern}")
    return matches[-1]


def occupation_matrices(text):
    headers = list(re.finditer(
        r"atom\s*=\s*(\d+)\s+type\s*=\s*1\s+l\s*=\s*3\s+onsite density matrix", text
    ))[-4:]
    if [int(header[1]) for header in headers] != [1, 2, 3, 4]:
        raise ValueError("Incomplete final four-site U 5f matrix block")
    matrices = []
    for header in headers:
        block = text[header.end():header.end() + 2200]
        spins = []
        for spin in (1, 2):
            match = re.search(r"spin component\s+" + str(spin) + r"\s*\n\s*\n((?:[^\n]+\n){7})", block)
            if match is None:
                raise ValueError(f"Missing spin channel {spin} on U{header[1]}")
            spins.append([list(map(float, line.split())) for line in match[1].splitlines()])
        matrices.append(spins)
    result = np.array(matrices)
    if result.shape != (4, 2, 7, 7) or not np.isfinite(result).all():
        raise ValueError("Invalid shape or nonfinite occupation matrices")
    return result


def distances(matrix, candidates, branch):
    result = np.full(len(candidates), np.inf)
    actions = zip(branch["old_to_new_site_index"], branch["global_spin_factor"], branch["real_f_rotation"])
    for permutation, spin, rotation in actions:
        rotated = rotation @ matrix @ rotation.T
        if spin == -1:
            rotated = rotated[:, ::-1]
        transformed = np.empty_like(rotated)
        transformed[permutation] = rotated
        rms = np.sqrt(np.mean((candidates - transformed) ** 2, axis=(1, 2, 3, 4)))
        result = np.minimum(result, rms)
    return result



def difference(a, b):
    return float((Decimal(str(a)) - Decimal(str(b))) * 1000)


def parse_output(out, osz, stdout):
    energy = float(last_match(r'free\s+energy\s+TOTEN\s*=\s*('+NUMBER+')', out)[1])
    sigma0 = float(last_match(r'energy\(sigma->0\)\s*=\s*('+NUMBER+')', out)[1])
    ediff = float(last_match(r'\bEDIFF\s*=\s*('+NUMBER+')', out)[1])
    nelm = int(last_match(r'\bNELM\s*=\s*(\d+)', out)[1])
    step = int(last_match(r'Iteration\s+\d+\(\s*(\d+)\s*\)', out)[1])
    residual = last_match(r'total energy-change \(2\. order\)\s*:\s*('+NUMBER+r')\s*\(\s*('+NUMBER+r')', out)
    changes = [float(residual[1]), float(residual[2])]
    oszrow = last_match(r'^\s*(?:DAV|RMM|CGA):\s*(\d+|\*+)\s+'+NUMBER+r'\s+('+NUMBER+r')\s+('+NUMBER+r')', osz)
    assert (int(oszrow[1]) == step if oszrow[1].isdigit() else step >= 1000)
    assert np.allclose(changes, [float(oszrow[2]),float(oszrow[3])],rtol=1e-4,atol=1e-15)
    # OSZICAR prints fewer energy digits than OUTCAR.
    osz_energy=Decimal(last_match(r'\bF=\s*('+NUMBER+')',osz)[1])
    osz_rounding=0.5*10.0**osz_energy.as_tuple().exponent
    assert abs(float(osz_energy)-energy) <= osz_rounding+5e-9
    normal = 'General timing and accounting' in out
    residuals_pass = max(abs(x) for x in changes) < ediff
    ediff_stop = 'aborting loop because EDIFF is reached' in out
    assert ediff == 1e-8
    assert int(last_match(r'\bNSW\s*=\s*(\d+)',out)[1]) == 0
    assert int(last_match(r'\bISYM\s*=\s*(\d+)',out)[1]) == 0
    magblock = out[out.rindex('magnetization (x)'):]
    moments=[]
    for site in range(1,5):
        moments.append(float(last_match(r'^\s*'+str(site)+r'(?:\s+'+NUMBER+r'){4}\s+('+NUMBER+r')\s*$',magblock)[1]))
    row = dict(energy_eV_cell=energy,energy_sigma0_eV_cell=sigma0,ediff_eV=ediff,
               electronic_steps=step,iteration_limit=nelm,at_iteration_limit=step==nelm,
               final_dE_eV=changes[0],final_dE_band_eV=changes[1],
               residuals_pass=residuals_pass,ediff_stop_reported=ediff_stop,
               normal_termination=normal,scf_converged=bool(normal and residuals_pass and ediff_stop),
               convergence_status=('converged_at_iteration_limit' if step==nelm else 'converged')
                    if normal and residuals_pass and ediff_stop else 'not_converged',
               cell_spin_moment_muB=float(last_match(r'\bmag\s*=\s*('+NUMBER+')',osz)[1]),
               U_spin_pattern=''.join('+' if x>0 else '-' if x<0 else '0' for x in moments),
               wavecar_read='the wavecar file was read successfully' in stdout.lower(),
               chgcar_read='charge-density read from file:' in stdout.lower())
    row.update({f'U{i+1}_spin_moment_muB':m for i,m in enumerate(moments)})
    return row,occupation_matrices(out)


def recompute(root=None):
    root=Path(root) if root else Path(__file__).resolve().parents[1]
    data=root/'data/UO2_restarts'
    records=json.loads((data/'run_manifest.json').read_text())
    account={x['JobIDRaw']:x for x in json.loads((data/'accounting.json').read_text())}
    provenance=json.loads((data/'provenance.json').read_text())
    archive=data/'raw_outputs.tar.gz'
    assert hashlib.sha256(archive.read_bytes()).hexdigest()==provenance['source_archive_sha256']
    bundles={}
    for branch in EXPECTED_SPINS:
        with np.load(root/'data/UO2_classification/matrices'/f'{branch}.npz',allow_pickle=False) as z:
            bundles[branch]=dict(z)
    rows=[];matrix_rows=[];history={};hashes=[];screen_distances=[]
    with tarfile.open(archive,'r:gz') as tar:
        for member in tar.getmembers():
            assert member.isfile()
            hashes.append(dict(archive_member=member.name,sha256=hashlib.sha256(tar.extractfile(member).read()).hexdigest()))
        for r in records:
            branch,seed,stage=r['branch'],r['seed'],r['stage']
            prefix=f'{stage}/{branch}/{seed}'
            def read(name):return tar.extractfile(prefix+'/'+name).read().decode(errors='replace')
            row,matrix=parse_output(read('OUTCAR'),read('OSZICAR'),read('slurm-'+r['job_id']+'.out'))
            incar=read('INCAR');active={}
            for line in incar.splitlines():
                clean=re.split(r'[#!]',line)[0]
                if '=' in clean:
                    k,v=clean.split('=',1);active[k.strip().upper()]=v.strip()
            assert active.get('OCCEXT','0') in ('0','0.0')
            assert active.get('NUPDOWN') == ('0' if branch=='AFM' else None)
            assert list(map(int,read('KPOINTS').splitlines()[3].split()))==[4,4,4]
            posbytes=read('POSCAR').encode()
            expected=r.get('sha256',r.get('source_hashes',{}))
            assert hashlib.sha256(posbytes).hexdigest()==expected['POSCAR']
            assert row['wavecar_read'] if r['checkpoint']=='WAVECAR' else row['chgcar_read']
            z=bundles[branch];idx=list(z['seed_name']).index(seed)
            energy=row['energy_eV_cell'];rms=distances(matrix,z['matrices'],z)
            matches=(rms<=MATRIX_TOL)&(np.abs(energy-z['energy_eV'])<=ENERGY_TOL)
            previous=history.get((branch,seed))
            reference_energy=previous[0]['energy_eV_cell'] if previous else float(z['energy_eV'][idx])
            reference_matrix=previous[1] if previous else z['matrices'][idx]
            row=dict(branch=branch,seed=seed,stage=stage,job_id=r['job_id'],
                selected_as='close_pair' if seed.startswith('seed_') else 'screening_minimum',
                original_group=str(z['basin'][idx]),checkpoint=r['checkpoint'],
                nupdown_constraint='0' if branch=='AFM' else 'none',
                slurm_state=account[r['job_id']]['State'],slurm_exit_code=account[r['job_id']]['ExitCode'],
                **row,
                spin_pattern_retained=row['U_spin_pattern']==EXPECTED_SPINS[branch],
                original_energy_eV_cell=float(z['energy_eV'][idx]),
                delta_from_screen_meV_cell=difference(energy,z['energy_eV'][idx]),
                delta_from_screen_meV_fu=difference(energy,z['energy_eV'][idx])/4,
                rms_to_screen=float(rms[idx]),within_screen_thresholds=bool(matches[idx]),
                previous_stage=previous[0]['stage'] if previous else 'screening',
                previous_energy_eV_cell=reference_energy,
                delta_from_previous_meV_cell=difference(energy,reference_energy),
                rms_to_previous=float(distances(matrix,reference_matrix[None],z)[0]),
                matching_screen_groups=';'.join(sorted(set(z['basin'][matches].tolist()))),
                nearest_screen_seed=str(z['seed_name'][np.argmin(rms)]))
            row['reproduces_screen_converged']=bool(row['scf_converged'] and row['within_screen_thresholds'])
            rows.append(row);history[branch,seed]=(row,matrix)
            for j in range(71):
                screen_distances.append(dict(branch=branch,seed=seed,stage=stage,screen_seed=str(z['seed_name'][j]),
                    rms=float(rms[j]),abs_energy_difference_eV_cell=abs(float(energy-z['energy_eV'][j])),
                    within_thresholds=bool(matches[j])))
            for site in range(4):
                for spin in range(2):
                    m=matrix[site,spin]
                    matrix_rows.append(dict(branch=branch,seed=seed,stage=stage,U_site=f'U{site+1}',spin=('up','down')[spin],
                        **{f'n_{i}{j}':float(m[i,j]) for i in range(7) for j in range(7)},trace=float(np.trace(m))))
    latest=[v[0] for v in history.values()]
    pairs=[]
    for branch,a,b in [('FM','seed_02_f10_f12','seed_17_f13_f15'),('FERRI','seed_03_f10_f13','seed_18_f13_f16')]:
        ra,ma=history[branch,a];rb,mb=history[branch,b];z=bundles[branch]
        ia=list(z['seed_name']).index(a);ib=list(z['seed_name']).index(b)
        old_rms=float(distances(z['matrices'][ia],z['matrices'][ib:ib+1],z)[0])
        new_rms=float(distances(ma,mb[None],z)[0]);delta=abs(difference(ra['energy_eV_cell'],rb['energy_eV_cell']))
        pairs.append(dict(branch=branch,seed_a=a,seed_b=b,
            screen_abs_delta_meV_cell=abs(difference(z['energy_eV'][ia],z['energy_eV'][ib])),screen_rms=old_rms,
            restart_abs_delta_meV_cell=delta,restart_abs_delta_meV_fu=delta/4,restart_rms=new_rms,
            both_converged=bool(ra['scf_converged'] and rb['scf_converged']),
            restart_within_thresholds=bool(new_rms<=MATRIX_TOL and delta<=ENERGY_TOL*1000)))
    return dict(attempts=rows,latest=latest,pairs=pairs,final_occupation_matrices=matrix_rows,
                distances_to_screen=screen_distances,source_hashes=hashes)


def write_tables(result,directory):
    directory=Path(directory);directory.mkdir(parents=True,exist_ok=True)
    for name,rows in result.items():
        with (directory/f'{name}.csv').open('w',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');writer.writeheader();writer.writerows(rows)


def verify_reference(result,directory):
    for name,rows in result.items():
        with (Path(directory)/f'{name}.csv').open(newline='') as f:stored=list(csv.DictReader(f))
        assert len(stored)==len(rows),(name,'row count')
        for expected,actual in zip(stored,rows):
            assert set(expected)==set(actual),(name,'columns')
            for key,value in actual.items():
                if isinstance(value,float):
                    assert np.isclose(float(expected[key]),value,rtol=1e-10,atol=1e-12),(name,key)
                else:assert expected[key]==str(value),(name,key)
    return {'attempts':len(result['attempts']),'latest_endpoints':len(result['latest']),
            'latest_converged':sum(r['scf_converged'] for r in result['latest']),
            'occupation_matrix_rows':len(result['final_occupation_matrices']),
            'distances_to_screen':len(result['distances_to_screen']),'status':'verified'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--output-dir',type=Path)
    args=parser.parse_args();result=recompute(args.root)
    if args.output_dir:
        if args.output_dir.exists():parser.error('Output directory already exists; choose a new directory.')
        write_tables(result,args.output_dir)
    print(json.dumps(verify_reference(result,args.root/'data/UO2_restarts'),indent=2))

if __name__=='__main__':main()
