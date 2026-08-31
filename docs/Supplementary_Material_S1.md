# Supplementary Material S1

## Project repository and traceability

This supplement complements the article and provides the full methodological traceability for the search and screening workflow used in the study.

Project files:

- [README.md](../README.md)
- [triagem_etapa2_semantica.py](../triagem_etapa2_semantica.py)
- [triagem_etapa2_resultado.csv](../triagem_etapa2_resultado.csv)
- [docs/estrategia_busca_pilares.md](estrategia_busca_pilares.md)
- [docs/queries_pilares.csv](queries_pilares.csv)

## Search strategy by pillar

The literature review was organised around the following thematic pillars:

- P1: FPSO hull structure and naval engineering
- P2: CAD/BIM/PLM interoperability and engineering data exchange
- P3: OCX, STEP, IFC and neutral exchange standards
- P4: Digital Thread, Digital Twin and lifecycle integration
- P5: systematic review and state-of-the-art literature

## Representative Boolean queries

### P1 – FPSO hull structure and naval engineering

```text
("FPSO" OR "floating production storage and offloading")
AND ("hull" OR "ship hull" OR "naval structure" OR "shipbuilding")
AND ("interoperability" OR "data exchange" OR "digital thread" OR "engineering data")
```

### P2 – CAD/BIM/PLM interoperability

```text
("CAD interoperability" OR "BIM interoperability" OR "CAx integration" OR "PLM integration")
AND ("data exchange" OR "engineering information exchange" OR "model conversion")
AND ("Aveva Marine" OR "SmartMarine 3D" OR "AVEVA E3D" OR "Tribon" OR "marine design")
```

### P3 – OCX and neutral exchange standards

```text
("OCX" OR "Open Class eXchange" OR "STEP" OR "ISO 10303" OR "ISO 15926" OR "IFC")
AND ("interoperability" OR "neutral exchange" OR "engineering data standard")
AND ("naval" OR "shipbuilding" OR "offshore" OR "marine")
```

### P4 – Digital Twin and Digital Thread

```text
("Digital Twin" OR "Digital Thread" OR "Digital Shipyard")
AND ("shipbuilding" OR "marine engineering" OR "offshore engineering")
AND ("data integration" OR "lifecycle integration" OR "connected engineering")
```

### P5 – Systematic review and state of the art

```text
("systematic literature review" OR "literature review" OR "state of the art" OR "mapping study")
AND ("interoperability" OR "data exchange" OR "digital thread")
AND ("FPSO" OR "naval" OR "shipbuilding" OR "offshore")
```

## Search fields and database logic

The search was implemented in the following fields, according to the database:

- SCOPUS: TITLE-ABS-KEY
- Web of Science: TS (Topic Search)
- ScienceDirect: Title/Abstract/Keywords
- SciELO: all available indexes
- Taylor & Francis Online: Abstract/Title/Keywords

## Screening and traceability

The method used a hybrid workflow combining:

- duplicate detection by DOI and title
- exclusion criteria EX-01 to EX-07
- semantic similarity based on sentence-transformers/all-mpnet-base-v2
- human adjudication for uncertainty-flagged records

This documentation is retained to ensure that the evidence base, search strategy, and final screening decisions can be traced independently from the article narrative.
