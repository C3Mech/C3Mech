# C3Mech

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

C3Mech is a comprehensive chemical kinetic model for conventional and renewable
fuels, including hydrocarbons, hydrogen, ammonia, and oxygenated fuels. Its
modular structure supports models tailored to different fuel mixtures.

## Download models

**[Download C3MechV4.2.0-rc.3](https://github.com/C3Mech/C3Mech/releases/tag/V4.2.0-rc.3)**

The release ZIP contains the full model and smaller submodels in CHEMKIN and
Cantera YAML formats, with thermochemistry and transport data.
The README inside the ZIP explains which files to use.

This prerelease of C3MechV4.2.0 incorporates optimized ammonia chemistry and
will supersede C3MechV4.0.1. See the
[release notes](RELEASES/V4.2.0/RELEASE_NOTES.md) for the changes.
Earlier versions are available on the [releases page](https://github.com/C3Mech/C3Mech/releases).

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

## Source and support

For custom model combinations, see the [compiler instructions](COMPILER/README.md).
Ready-to-use compiled models are distributed through the releases.

For questions, [open an issue](https://github.com/C3Mech/C3Mech/issues) or contact
[Luna Pratali Maffei](mailto:luna.pratali@polimi.it) or
[Raymond Langer](mailto:r.langer@itv.rwth-aachen.de).
Model files are licensed under [CC BY 4.0](LICENSE); the compiler and
species-dictionary tools retain their MIT licenses.
