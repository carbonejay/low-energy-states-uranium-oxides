"""Parse deposited UO2 symmetry, reranking and relaxed-state outputs.

Python 3.10+, NumPy. Run from any directory. No cluster or VASP required.
"""
from pathlib import Path
import csv, hashlib, io, json, re, tarfile
import numpy as np
from uo2_restarts import occupation_matrices, distances, NUMBER

def last(pattern,text,default=None):
    m=list(re.finditer(pattern,text,re.MULTILINE))
    return m[-1][1] if m else default

def settings(text):
    result={}
    for line in text.splitlines():
        for part in re.split(r'[#!]',line)[0].split(';'):
            if '=' in part:
                k,v=part.split('=',1);result[k.strip().upper()]=v.strip()
    return result

def structure(text):
    lines=text.splitlines();scale=float(lines[1]);cell=np.array([list(map(float,l.split())) for l in lines[2:5]])*scale
    n=sum(map(int,lines[6].split()));k=7
    if lines[k].lower().startswith('s'):k+=1
    direct=lines[k].lower().startswith('d');pos=np.array([list(map(float,l.split()[:3])) for l in lines[k+1:k+1+n]])
    frac=pos if direct else pos*scale@np.linalg.inv(cell)
    return cell,frac

def parse(out,osz,incar,kpoints):
    active=settings(incar)
    def val(k):return float(last(r'\b'+k+r'\s*=\s*('+NUMBER+')',out))
    e=float(last(r'free\s+energy\s+TOTEN\s*=\s*('+NUMBER+')',out))
    without=float(last(r'energy\s+without entropy\s*=\s*('+NUMBER+')',out))
    sigma0=float(last(r'energy\(sigma->0\)\s*=\s*('+NUMBER+')',out))
    steps=list(re.finditer(r'Iteration\s+(\d+)\(\s*(\d+)\)',out));tail=out[steps[-1].start():]
    residual=list(re.finditer(r'total energy-change \(2\. order\)\s*:\s*('+NUMBER+r')\s*\(\s*('+NUMBER+r')',tail))[-1]
    de,db=map(float,residual.groups());ediff=val('EDIFF');normal='General timing and accounting' in out
    stopped='aborting loop because EDIFF is reached' in tail
    spin=int(val('ISPIN'));mom=np.zeros(12)
    if spin==2:
        block=out[out.rindex('magnetization (x)'):]
        found={}
        for line in block.splitlines()[1:]:
            fields=line.split()
            if fields and fields[0].isdigit():
                site=int(fields[0])
                if 1 <= site <= 12:found[site]=float(fields[-1])
                if len(found)==12:break
        assert sorted(found)==list(range(1,13))
        mom=np.array([found[i] for i in range(1,13)])
    forceblock=out[out.rindex('POSITION'):].splitlines()[2:14]
    forces=np.array([list(map(float,l.split()[-3:])) for l in forceblock]);assert forces.shape==(12,3)
    stress=last(r'^\s*in kB\s+('+NUMBER+r'(?:\s+'+NUMBER+r'){5})',out)
    matrix=occupation_matrices(out)
    vals=np.linalg.eigvalsh(matrix)
    result=dict(energy_free_eV_cell=e,energy_without_entropy_eV_cell=without,energy_sigma0_eV_cell=sigma0,
        EDIFF_eV=ediff,final_dE_eV=de,final_dE_band_eV=db,electronic_steps=int(steps[-1][2]),ionic_steps=int(steps[-1][1]),
        NELM=int(val('NELM')),NSW=int(val('NSW')),ISIF=int(val('ISIF')),IBRION=int(val('IBRION')),ISYM=int(val('ISYM')),ISPIN=spin,
        ENCUT_eV=val('ENCUT'),SIGMA_eV=val('SIGMA'),EDIFFG_eV_A=val('EDIFFG'),
        NUPDOWN_effective=val('NUPDOWN'),NUPDOWN_input=active.get('NUPDOWN','not_set'),
        normal_termination=normal,ediff_stop_reported=stopped,
        scf_converged=normal and stopped and max(abs(de),abs(db))<ediff,
        structural_accuracy_reached='reached required accuracy' in out,
        max_force_eV_A=float(np.linalg.norm(forces,axis=1).max()),stress_kbar=stress,
        cell_spin_moment_muB=float(last(r'\bmag\s*=\s*('+NUMBER+')',osz,'0')),
        U_spin_pattern=''.join('+' if m>0 else '-' if m<0 else '0' for m in mom[:4]),
        kmesh='x'.join(kpoints.splitlines()[3].split()),
        vasp_version=last(r'^\s*(vasp\.[^\n]+)',out),
        input_output_ionic_settings_agree=all(float(active.get(k,str(val(k))))==val(k) for k in ['NSW','IBRION','ISIF']),
        INCAR_NSW=active.get('NSW','not_set'),INCAR_IBRION=active.get('IBRION','not_set'))
    result.update({f'U{i+1}_spin_moment_muB':float(m) for i,m in enumerate(mom[:4])})
    result['non_U_plus_interstitial_spin_muB']=result['cell_spin_moment_muB']-float(mom[:4].sum())
    return result,matrix,vals

def recompute(root=None):
    root=Path(root) if root else Path(__file__).resolve().parents[1];folder=root/'data/UO2_support'
    manifest=json.loads((folder/'metadata/run_manifest.json').read_text());rows=[];matrices=[];sites=[];arrays={};structs={};hashes=[]
    archives={name:tarfile.open(folder/name) for name in {r['archive'] for r in manifest}}
    try:
        for r in manifest:
            key=r['record_id'];tar=archives[r['archive']];cache={}
            def read(name):
                if name in cache:return cache[name]
                data=tar.extractfile(key+'/'+name).read()
                assert hashlib.sha256(data).hexdigest()==r['sha256'][name],(key,name)
                cache[name]=data.decode(errors='replace')
                return cache[name]
            for name,sha in r['sha256'].items():
                read(name);hashes.append(dict(record_id=key,file=name,sha256=sha))
            row,a,eig=parse(read('OUTCAR'),read('OSZICAR'),read('INCAR'),read('KPOINTS'))
            row=dict(record_id=key,source_directory=r['source_directory'],**row);rows.append(row);arrays[key]=a
            c,pos=structure(read('POSCAR'));structs[key]=(c,pos)
            row['initial_volume_A3']=float(abs(np.linalg.det(c)))
            out=read('OUTCAR')
            block=out[out.rindex('direct lattice vectors'):].splitlines()[1:4]
            output_cell=np.array([list(map(float,line.split()[:3])) for line in block])
            block=out[out.rindex('POSITION'):].splitlines()[2:14]
            output_frac=np.array([list(map(float,line.split()[:3])) for line in block])@np.linalg.inv(output_cell)
            delta=output_frac-pos;delta-=np.round(delta)
            row['output_cell_change_from_POSCAR_A']=float(abs(output_cell-c).max())
            row['output_max_position_change_from_POSCAR_A']=float(np.linalg.norm(delta@c,axis=1).max())
            if row['NSW']==0:
                assert row['output_cell_change_from_POSCAR_A']<1e-7,key
                assert row['output_max_position_change_from_POSCAR_A']<2e-5,key
            if r['sha256'].get('CONTCAR') and read('CONTCAR').strip():
                cf,pf=structure(read('CONTCAR'));row['final_volume_A3']=float(abs(np.linalg.det(cf)))
                row['max_cell_change_A']=float(abs(c-cf).max())
            for i in range(4):
                site=dict(record_id=key,U_site=i+1,spin_moment_muB=row[f'U{i+1}_spin_moment_muB'],
                    trace_total=float(np.trace(a[i,0]+a[i,1])),trace_spin_difference=float(np.trace(a[i,0]-a[i,1])),
                    n_eigenvalues_above_075=int((eig[i]>.75).sum()))
                for spin in range(2):
                    site.update({f'spin{spin+1}_eig{j+1}':float(v) for j,v in enumerate(eig[i,spin])})
                    matrices.append(dict(record_id=key,U_site=i+1,spin_channel=spin+1,**{f'n{j+1}{k+1}':float(a[i,spin,j,k]) for j in range(7) for k in range(7)}))
                sites.append(site)
    finally:
        for t in archives.values():t.close()
    byid={r['record_id']:r for r in rows};sym=[]
    for branch in ['AFM','FM','FiM','NM']:
        k0=f'symmetry/isym0/{branch}_isym0';k1=f'symmetry/isym1/{branch}_isym1';a,b=byid[k0],byid[k1]
        sym.append(dict(branch=branch,ISYM0_energy_eV_cell=a['energy_free_eV_cell'],ISYM1_energy_eV_cell=b['energy_free_eV_cell'],
            delta_ISYM1_minus_ISYM0_meV_fu=(b['energy_free_eV_cell']-a['energy_free_eV_cell'])*250,
            ISYM0_converged=a['scf_converged'],ISYM1_converged=b['scf_converged'],
            ISYM0_spin_pattern=a['U_spin_pattern'],ISYM1_spin_pattern=b['U_spin_pattern'],
            same_input_geometry=bool(all(np.allclose(x,y,atol=1e-9,rtol=0) for x,y in zip(structs[k0],structs[k1])))))
    relaxed=[]
    for branch,folderbranch,seed in [('AFM','AFM','nd_029'),('FERRI','ferri','ferri_048'),('FM','FM','fm_043')]:
        key='fixed_cell/'+folderbranch;row=byid[key].copy()
        with np.load(root/'data/UO2_classification/matrices'/f'{branch}.npz') as z:
            idx=list(z['seed_name']).index(seed);rms=distances(arrays[key],z['matrices'],z)[idx]
            row.update(branch=branch,screening_seed=seed,rms_from_screen=float(rms),
                delta_from_relaxed_AFM_meV_fu=(row['energy_free_eV_cell']-byid['fixed_cell/AFM']['energy_free_eV_cell'])*250)
        relaxed.append(row)
    latest=[]
    for branch,seeds in [('AFM',['nd_024','nd_029','nd_039']),('FERRI',['ferri_039','ferri_043','ferri_048']),('FM',['fm_043'])]:
        for seed in seeds:
            initial=f'reranking/{branch}/{seed}';continued=f'reranking/FIG2B_RECOVERY_20261027/{branch}/{seed}'
            key=continued if continued in byid else initial
            row=byid[key].copy();row.update(branch=branch,screening_seed=seed,initial_rerank_record=initial,continuation_used=continued in byid)
            with np.load(root/'data/UO2_classification/matrices'/f'{branch}.npz') as z:
                idx=list(z['seed_name']).index(seed)
                row['rms_from_screen']=float(distances(arrays[key],z['matrices'],z)[idx])
                row['screening_energy_eV_cell']=float(z['energy_eV'][idx])
            latest.append(row)
    reference=byid['reranking/NUPDOWN_FREE/round4_ai_afm_012']['energy_free_eV_cell'];best=[]
    for seed in ['nd_024','r3_ai_afm_001','round4_ai_afm_001','round4_ai_afm_004','round4_ai_afm_012']:
        row=byid['reranking/NUPDOWN_FREE/'+seed].copy();row['delta_from_confirmatory_best_meV_fu']=(row['energy_free_eV_cell']-reference)*250;best.append(row)
    return dict(runs=rows,sites=sites,occupation_matrices=matrices,symmetry=sym,relaxed=relaxed,
        reranking_latest=latest,matched_AFM_comparison=best,source_hashes=hashes)

def table_path(directory,name):
    """Locate a result table or the source-hash table in the support layout."""
    return Path(directory)/('metadata' if name=='source_hashes' else 'tables')/(name+'.csv')

def write_tables(result,directory):
    """Write result CSVs under tables/ and source hashes under metadata/."""
    directory=Path(directory);directory.mkdir(parents=True,exist_ok=True)
    for name,rows in result.items():
        keys=list(dict.fromkeys(k for row in rows for k in row))
        path=table_path(directory,name);path.parent.mkdir(parents=True,exist_ok=True)
        with path.open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(rows)

if __name__=='__main__':
    import argparse,tempfile
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output-dir',type=Path);args=p.parse_args();result=recompute()
    if args.output_dir:
        args.output_dir.mkdir(parents=True,exist_ok=False);write_tables(result,args.output_dir)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            write_tables(result,tmp)
            for name in result:
                assert table_path(tmp,name).read_bytes()==table_path(Path(__file__).resolve().parents[1]/'data/UO2_support',name).read_bytes(),name
    print(json.dumps({'records':len(result['runs']),'site_records':len(result['sites']),'status':'verified'}))
