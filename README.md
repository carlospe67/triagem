# Hull Data Interoperability for FPSO Projects

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Research](https://img.shields.io/badge/Scope-Systematic%20Literature%20Review-0A66C2)

</div>

This repository contains the computational workflow used to support a systematic literature review on hull data interoperability in FPSO projects, with emphasis on SmartMarine 3D, AVEVA Marine, AVEVA E3D, OCX, and engineering data exchange standards.

The project is aligned with the research draft:

- Title: Hull Data Interoperability for FPSO Projects: A Systematic Literature Review on OCX, S3D and AVEVA E3D & AVEVA Marine Integration
- Authors: Carlos Augusto Pereira (ORCID: https://orcid.org/0000-0002-5943-786X) and Roger Matsumoto Moreira (ORCID: https://orcid.org/0000-0001-6205-1071)
- Research domain: data interoperability, naval modeling, OCX, STEP AP242, digital thread, and technical traceability

## Overview

The workflow automates the preliminary screening of bibliographic records using semantic similarity and exclusion rules. It combines:

- reading a consolidated Excel file with bibliographic metadata;
- duplicate detection using title and DOI;
- semantic classification against thematic anchors;
- exclusion of records outside the research scope;
- export of results to CSV with decision, reason code, pillars, and justification.

## Research objective

The repository supports the early stage of a systematic review by enabling:

- reduction of manual screening effort;
- standardized inclusion and exclusion criteria;
- traceable and reproducible screening decisions;
- academic reuse of the methodological workflow.

## Repository structure

- `triagem_etapa2_semantica.py`: main processing script;
- `corpus_consolidado.xlsx`: input bibliographic dataset;
- `triagem_etapa2_resultado.csv`: exported triage results;
- `requirements.txt`: project dependencies;
- `CITATION.cff`: citation metadata;
- `LICENSE`: MIT license.

## Methodology summary

The triage process applies semantic embeddings and cosine similarity to compare article texts with thematic anchors associated with the study, including:

- data interoperability;
- naval engineering and FPSO hull design;
- OCX and neutral exchange standards;
- digital thread and digital twin concepts;
- systematic review methodology.

The final decision incorporates:

- duplicate records;
- empty abstracts;
- off-scope terminology;
- semantic relevance to the research objective;
- manual review for ambiguous cases.

## Requirements

- Python 3.10+
- pip
- internet access to download the `sentence-transformers` model during the first run

## Installation

```bash
python -m venv .venv
source .venv/bin/activate   # Linux/macOS
# or
.venv\Scripts\activate      # Windows PowerShell
pip install -r requirements.txt
```

## Execution

```bash
python triagem_etapa2_semantica.py
```

The script reads `corpus_consolidado.xlsx` and writes `triagem_etapa2_resultado.csv` with the following columns:

- `Key`
- `DOI`
- `Decisao`
- `Codigo_Motivo`
- `Pilares`
- `Prioritario`
- `Justificativa`

## Expected input format

The input dataset should contain, at minimum, the following columns:

- `Key`
- `Title`
- `Abstract Note`
- `DOI`
- `Manual Tags`

## Citation

This repository was prepared for academic research and systematic literature review workflows. A formal citation record is available in [`CITATION.cff`](CITATION.cff).

Suggested textual citation:

Pereira, C. A., & Moreira, R. M. (2026). Hull Data Interoperability for FPSO Projects: semantic triage for systematic literature review. GitHub. https://github.com/carlospe67/triagem

## License

This project is licensed under the MIT License. See [`LICENSE`](LICENSE) for details.

## Search strategy and evidence traceability

To support the article and the methodological discussion about query transparency, the project includes a pillar-based search strategy and a reproducibility trail:

- [docs/estrategia_busca_pilares.md](docs/estrategia_busca_pilares.md): structured search logic by research pillar
- [docs/queries_pilares.csv](docs/queries_pilares.csv): query candidates by pillar and database
- [docs/Supplementary_Material_S1.md](docs/Supplementary_Material_S1.md): supplementary material with representative query strings, database fields, and screening traceability
- [triagem_etapa2_resultado.csv](triagem_etapa2_resultado.csv): final triage decisions, reasons, pillars, and justification

This approach keeps the article readable while preserving the full methodological traceability requested by the advisor and by peer reviewers.

## Academic publication note

The repository was organized to support scholarly reference, reproducibility, and traceability in research articles, technical reports, and systematic review workflows.
