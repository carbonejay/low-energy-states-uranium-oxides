# Low-energy electronic and magnetic states in uranium oxides

Calculation inputs, structures, search results, and analysis code for *Systematic search of 5f occupations and magnetic configurations in uranium oxides using DFT+U calculations*, by Jacopo Carbone, Michel Sassi, Rizlan Bernier-Latmani, and Kevin M. Rosso.

The study samples initial uranium 5f occupations and collinear magnetic configurations to find competing low-energy DFT+U solutions. The UO₂ search also includes a prospective test of machine-learning-guided occupation sampling.

## Explore the results

Open [uranium_oxides_data.ipynb](uranium_oxides_data.ipynb) to view the saved tables and figures. To run the notebook, download the full repository and follow the [setup instructions](support/README.md#running-the-notebook).

- [data/](data/README.md): shared numerical tables, including the supplementary data for Notes S10 and S13.
- [analysis/](analysis/): scripts for the UO₂ classification, restart comparisons, and supporting records.

## Calculation files

Inputs and structures are organized by oxide: [UO₂](uo2/README.md), [γ-UO₃](uo3/), [α-U₃O₈](u3o8/), [δ-U₂O₅](u2o5/), [β-U₃O₇](u3o7/), and the [β-U₄O₉-derived model](u4o9/).

The UO₂ folder also links to the occupation-matrix guides, generators, and machine-learning package. The accompanying documentation identifies input examples, original calculation records, and gaps in output coverage. The β-U₄O₉-derived model has composition U₁₂₈O₂₈₆.
