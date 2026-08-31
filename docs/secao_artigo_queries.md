# Section for the article: database queries and pillar-based search strategy

## Recommended text for insertion in the article

The literature search was structured around five research pillars aligned with the study objective: FPSO hull structure and naval engineering, CAD/BIM/PLM interoperability, OCX and neutral exchange standards, digital thread and digital twin concepts, and systematic review methodology. For each pillar, search strings were adapted to the indexing logic of the selected databases and refined iteratively to balance recall and precision. This approach was chosen to avoid a single broad query that could dilute the thematic focus of the review while preserving reproducibility and traceability. The complete query strings, database filters, and search dates are reported in the supplementary material and can be reproduced from the project repository associated with this study. The resulting screening decisions, pillar assignments, and justifications are available in the traceability dataset associated with the project.

## Methodological table for the article

| Research pillar | Main theme | Search focus | Representative query foundation |
|---|---|---|---|
| P1 | FPSO hull structure and naval design | Offshore hull, shipbuilding, engineering integration | ("FPSO" OR "floating production storage and offloading") AND ("hull" OR "ship hull" OR "naval structure") AND ("interoperability" OR "data exchange" OR "engineering data") |
| P2 | CAD/BIM/PLM interoperability | Engineering model exchange and integration | ("CAD interoperability" OR "BIM interoperability" OR "PLM integration") AND ("data exchange" OR "engineering information exchange") AND ("Aveva Marine" OR "SmartMarine 3D" OR "AVEVA E3D" OR "Tribon") |
| P3 | OCX and exchange standards | Neutral standards for engineering data exchange | ("OCX" OR "Open Class eXchange" OR "STEP" OR "ISO 10303" OR "ISO 15926") AND ("interoperability" OR "neutral exchange") AND ("naval" OR "offshore" OR "shipbuilding") |
| P4 | Digital thread and digital twin | Connected engineering and lifecycle integration | ("Digital Twin" OR "Digital Thread") AND ("shipbuilding" OR "marine engineering" OR "offshore engineering") AND ("data integration" OR "lifecycle integration") |
| P5 | Systematic review and state of the art | Literature mapping and methodological synthesis | ("systematic literature review" OR "literature review" OR "state of the art") AND ("interoperability" OR "data exchange") AND ("FPSO" OR "naval" OR "shipbuilding") |

## Recommendation for publication format

To keep the article readable while preserving transparency, the preferred structure is:

1. brief methodological summary in the main text;
2. pillar-based table in the methodology section;
3. complete query strings in the supplementary appendix;
4. repository reference and traceability dataset for replication.

This strategy is consistent with the project workflow implemented in [triagem_etapa2_semantica.py](../triagem_etapa2_semantica.py) and with the screening results exported in [triagem_etapa2_resultado.csv](../triagem_etapa2_resultado.csv).

## Repository traceability

The full methodological traceability for this strategy is available in:

- [README.md](../README.md)
- [docs/estrategia_busca_pilares.md](estrategia_busca_pilares.md)
- [docs/queries_pilares.csv](queries_pilares.csv)
- [triagem_etapa2_semantica.py](../triagem_etapa2_semantica.py)
- [triagem_etapa2_resultado.csv](../triagem_etapa2_resultado.csv)
