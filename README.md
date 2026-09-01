# Hull Data Interoperability for FPSO Projects

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Research](https://img.shields.io/badge/Scope-Systematic%20Literature%20Review-0A66C2)

</div>

This repository is the official supplementary material for the article:

- Hull Data Interoperability for FPSO Projects: A Systematic Literature Review on OCX, S3D and AVEVA E3D & AVEVA Marine Integration
- Authors: Carlos Augusto Pereira and Roger Matsumoto Moreira

The repository preserves the methodological traceability underpinning the review, including the screening workflow, query catalogue, exclusion criteria, and final triage results. It functions as the companion evidence base for the article and should be treated as the official supplementary record.

## Scope

The project addresses hull data interoperability in FPSO projects, with emphasis on:

- Smart 3D (S3D)
- AVEVA Marine
- AVEVA E3D
- OCX and related neutral exchange standards
- digital thread, technical traceability, and data-quality requirements

## Repository structure

- `triagem_etapa2_semantica.py`: semantic screening workflow
- `corpus_consolidado.xlsx`: bibliographic dataset used as input
- `triagem_etapa2_resultado.csv`: final triage decisions and reasons
- `docs/Supplementary_Material_S1.md`: official supplementary material with detailed query strings and traceability
- `requirements.txt`: Python dependencies
- `CITATION.cff`: citation metadata
- `LICENSE`: MIT license

## What the repository contains

This project keeps the article concise while preserving the full evidence base for scrutiny and reproduction. It includes:

- duplicate detection and record normalization;
- semantic classification against five thematic pillars;
- application of explicit exclusion criteria;
- export of decision logs and justifications;
- detailed query traceability for each database and pillar.

## Methodological note

The article presents the consolidated narrative and findings. The detailed database queries, filters, and screening records are preserved in the supplementary document rather than in the main manuscript, which keeps the paper readable while maintaining methodological transparency and reproducibility.

## Reproduction

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\activate
# Linux/macOS
# source .venv/bin/activate

pip install -r requirements.txt
python triagem_etapa2_semantica.py
```

The script reads `corpus_consolidado.xlsx` and writes `triagem_etapa2_resultado.csv`.

## Search strategy and traceability

The detailed query catalogue, field configurations, and rationale for the five thematic pillars are documented in:

- [docs/Supplementary_Material_S1.md](docs/Supplementary_Material_S1.md)

This is the authoritative supplementary record for the search strategy used in the study.

## Citation

A formal citation record is available in [CITATION.cff](CITATION.cff).

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
