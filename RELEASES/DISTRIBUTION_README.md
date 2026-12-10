# C3MechV4.2.0

This distribution contains the compiled public submodels of C3MechV4.2.0-rc.3.
The model and its supporting ammonia manuscript remain under review.

For the complete model, use [FULL_MODEL/](FULL_MODEL/):

```text
FULL_MODEL/
├── C3MechV4.2.0.CKI       # CHEMKIN-format mechanism (LMRR; uses LOWMX/LOWSP and TROEMX/TROESP keywords)
├── C3MechV4.2.0.THERM     # Thermochemistry
├── C3MechV4.2.0.TRAN      # Transport
├── C3MechV4.2.0.yaml      # Cantera YAML mechanism (LMRR)
└── LEGACY/
    └── C3MechV4.2.0_IC.CKI
```

The full model includes all supplied submodules and their low- and
high-temperature chemistry. Open [MODEL_CATALOG.md](MODEL_CATALOG.md) to choose
a smaller submodel. Each model
has a model identifier, abbreviated MID, which should be reported when the
model is used. Each submodel provides a CHEMKIN-format mechanism, thermochemistry and
transport files, together with a Cantera YAML mechanism.

We recommend the [linear mixture rule in reduced pressure (LMRR)](https://doi.org/10.1016/j.proci.2016.06.068).
In the CHEMKIN-format LMRR mechanism, collider-dependent falloff is specified
using `LOWMX`, `LOWSP`, `TROEMX` and `TROESP`. The Cantera YAML models implement
LMRR using [native `linear-Burke` reactions](https://cantera.org/stable/reference/kinetics/rate-constants.html#linear-burke-rate-expressions).
For simulation software that reads mechanisms in CHEMKIN format but does not
support LMRR, `LEGACY/` provides an independent-collider (IC) mechanism file.
The IC formulation does not use these keywords. Both variants use the same
thermochemistry and transport data.

The adopted ammonia chemistry was optimized using LMRR. Both formulations gave
comparable overall agreement with the ammonia combustion database examined in
[Girhe et al.](https://doi.org/10.26434/chemrxiv.15011965/v1). See the
[comparison below](#lmrr-and-ic-comparison) for the quantitative details.

Compiled models are organized in folders such as `C0/` and `C1-C2/`.
Each submodel uses the following layout. Here,
`<model>` stands for the filename prefix, which includes the C3Mech version,
model identifier and temperature range where applicable.

```text
<group>/
└── <submodel>/
    ├── <model>.CKI       # CHEMKIN-format mechanism (LMRR; uses LOWMX/LOWSP and TROEMX/TROESP keywords)
    ├── <model>.THERM     # Thermochemistry
    ├── <model>.TRAN      # Transport
    ├── <model>.yaml      # Cantera YAML mechanism (LMRR)
    └── LEGACY/
        └── <model>_IC.CKI
```

The YAML mechanism uses Cantera's native `linear-Burke` reactions.
For Cantera, load the `.yaml` file using Cantera 3.1 or later. For software
that reads CHEMKIN format, use the `.CKI` file together with its matching
`.THERM` and `.TRAN` files. Use `LEGACY/<model>_IC.CKI` when the solver does
not support LMRR, together with the property files in its parent directory.

The current species dictionary is in
[SPECIES_DICTIONARY/species_dict.pdf](SPECIES_DICTIONARY/species_dict.pdf).
The CSV in the same directory contains the corresponding source definitions.
[MANIFEST.json](MANIFEST.json) records the source identity, model inventory
and file checksums.

Read [RELEASE_NOTES.md](RELEASE_NOTES.md) for the model changes and citation
requirements.
The model files use the [CC BY 4.0 license](LICENSE); see
[USAGE_TERMS.md](USAGE_TERMS.md) and [CITATION.cff](CITATION.cff).

Source and compilation instructions are available from the
[public repository](https://github.com/C3Mech/C3Mech/tree/dev).
The fixed release is [V4.2.0-rc.3](https://github.com/C3Mech/C3Mech/releases/tag/V4.2.0-rc.3).

## What to cite

Cite the C3Mech publication and its corrigendum. If you use the adopted
ammonia chemistry, also cite the ammonia paper.

<!-- BEGIN GENERATED CITATIONS -->

- L. Pratali Maffei et al. (2025). [Modeling combustion chemistry using C3MechV4.0: An extension to mixtures of hydrogen, ammonia, alkanes, and cycloalkanes](https://doi.org/10.1016/j.jaecs.2025.100385). *Applications in Energy and Combustion Science*, 24, 100385.
- L. Pratali Maffei et al. (2026). [Corrigendum to “Modeling Combustion Chemistry using C3MechV4.0: An extension to mixtures of hydrogen, ammonia, alkanes, and cycloalkanes”](https://doi.org/10.1016/j.jaecs.2026.100462). *Applications in Energy and Combustion Science*, 26, 100462.
- S. Girhe et al. (2026). [Ammonia combustion kinetic model optimization using elementary rate coefficient and global combustion data](https://doi.org/10.26434/chemrxiv.15011965/v1). *ChemRxiv* preprint. Under review at *Combustion and Flame*.

<details>
<summary>BibTeX</summary>

```bibtex
@article{c3mech_v4_publication,
  author = {Pratali Maffei, Luna and
             Langer, Raymond and
             Murakami, Yuki and
             Wagnon, Scott W. and
             Wang, Pengzhi and
             Liu, Jiaxin and
             Raza, Mohsin and
             Zhu, Yuxiang and
             Girhe, Sanket and
             Schwenzer, Christian and
             Beeckmann, Joachim and
             Klippenstein, Stephen J. and
             Faravelli, Tiziano and
             Pitsch, Heinz and
             Senecal, Peter Kelly and
             Curran, Henry J.},
  title = {Modeling combustion chemistry using {C3MechV4.0}: An extension to mixtures of hydrogen, ammonia, alkanes, and cycloalkanes},
  year = {2025},
  journal = {Applications in Energy and Combustion Science},
  volume = {24},
  pages = {100385},
  doi = {10.1016/j.jaecs.2025.100385}
}

@article{c3mech_v4_corrigendum,
  author = {Pratali Maffei, Luna and
             Langer, Raymond and
             Murakami, Yuki and
             Wagnon, Scott W. and
             Wang, Pengzhi and
             Liu, Jiaxin and
             Raza, Mohsin and
             Zhu, Yuxiang and
             Girhe, Sanket and
             Schwenzer, Christian and
             Beeckmann, Joachim and
             Klippenstein, Stephen J. and
             Faravelli, Tiziano and
             Pitsch, Heinz and
             Senecal, Peter Kelly and
             Curran, Henry J.},
  title = {Corrigendum to “Modeling Combustion Chemistry using {C3MechV4.0}: An extension to mixtures of hydrogen, ammonia, alkanes, and cycloalkanes” [{Appl. Energy Combust. Sci.} 24 (2025) 100385]},
  year = {2026},
  journal = {Applications in Energy and Combustion Science},
  volume = {26},
  pages = {100462},
  doi = {10.1016/j.jaecs.2026.100462}
}

@misc{c3mech_v4_2_manuscript,
  author = {Girhe, Sanket and
             Loffredo, Francesca and
             Langer, Raymond and
             Pitsch, Heinz},
  title = {Ammonia combustion kinetic model optimization using elementary rate coefficient and global combustion data},
  year = {2026},
  howpublished = {ChemRxiv preprint},
  note = {Under review at Combustion and Flame},
  doi = {10.26434/chemrxiv.15011965/v1}
}
```

</details>

<!-- END GENERATED CITATIONS -->

## LMRR and IC comparison

The following comparison concerns the optimized ammonia model and database
examined in [Girhe et al.](https://doi.org/10.26434/chemrxiv.15011965/v1).

Across the 1,138 experimental curves, their mean absolute
prediction difference was **0.18 ± 0.23%** (mean ± standard deviation across
curve means). Each difference was normalized by that curve's peak LMRR
prediction before averaging within the curve, and all curves received equal
weight in the reported mean and standard deviation.
