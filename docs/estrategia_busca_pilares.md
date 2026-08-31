# Estratégia de busca e rastreio por pilares

Este documento consolida a estratégia de busca recomendada para a revisão sistemática e para a redação do artigo. A proposta segue a lógica já adotada no pipeline de triagem semântica, em que os artigos são classificados em torno de cinco pilares temáticos definidos em [triagem_etapa2_semantica.py](../triagem_etapa2_semantica.py#L32-L80).

## Objetivo

Garantir rastreabilidade das consultas realizadas, facilitar a reprodução do estudo e permitir que o artigo apresente a estratégia de busca de forma estruturada, sem sobrecarregar o texto principal.

## Bases consultadas

A revisão foi estruturada considerando as bases acadêmicas mais adequadas para a área de engenharia naval, interoperabilidade de dados e sistemas CAD/PLM:

- Scopus
- Web of Science
- Google Scholar
- bases específicas de conferências e normas/técnicas quando relevantes para domínio de interoperabilidade naval

## Estrutura por pilares

### Pilar 1 — Estrutura de casco e engenharia naval FPSO

Tema central: FPSO hull, naval engineering, offshore structures, shipbuilding, design integration.

Query base (modelo genérico):

```text
("FPSO" OR "floating production storage and offloading")
AND ("hull" OR "ship hull" OR "naval structure" OR "shipbuilding")
AND ("interoperability" OR "data exchange" OR "digital thread" OR "engineering data")
```

Filtros sugeridos:

- artigos e conferências em engenharia, offshore, naval e produção
- remover duplicatas e registros fora do escopo
- priorizar publicações com abstract e keywords consistentes

### Pilar 2 — Interoperabilidade CAD/BIM/PLM e troca de dados de engenharia

Tema central: CAD interoperability, BIM integration, CAx, PLM, engineering information exchange.

Query base (modelo genérico):

```text
("CAD interoperability" OR "BIM interoperability" OR "CAx integration" OR "PLM integration")
AND ("data exchange" OR "engineering information exchange" OR "model conversion")
AND ("Aveva Marine" OR "SmartMarine 3D" OR "AVEVA E3D" OR "Tribon" OR "marine design")
```

Filtros sugeridos:

- limitar a estudos em engenharia de projeto, construção naval e sistemas de informação
- considerar trabalhos com foco em integração de dados e troca de modelos

### Pilar 3 — OCX, STEP, IFC e padrões neutros de troca

Tema central: OCX, ISO 10303, ISO 15926, STEP, IFC, neutral exchange standards.

Query base (modelo genérico):

```text
("OCX" OR "Open Class eXchange" OR "STEP" OR "ISO 10303" OR "ISO 15926" OR "IFC")
AND ("interoperability" OR "neutral exchange" OR "engineering data standard")
AND ("naval" OR "shipbuilding" OR "offshore" OR "marine")
```

Filtros sugeridos:

- priorizar artigos sobre padrões de troca e interoperabilidade de dados
- separar estudos de normas de domínio de estudos genéricos de BIM

### Pilar 4 — Digital Twin, Digital Thread e integração digital no shipyard

Tema central: digital twin, digital thread, engineering lifecycle, connected engineering.

Query base (modelo genérico):

```text
("Digital Twin" OR "Digital Thread" OR "Digital Shipyard")
AND ("shipbuilding" OR "marine engineering" OR "offshore engineering")
AND ("data integration" OR "lifecycle integration" OR "connected engineering")
```

Filtros sugeridos:

- priorizar artigos com relação explícita a asset lifecycle e engenharia de dados
- distinguir digital twin genérico de contexto naval e offshore

### Pilar 5 — Revisão sistemática e estado da arte

Tema central: metodologia de revisão sistemática, literature review, mapping study.

Query base (modelo genérico):

```text
("systematic literature review" OR "literature review" OR "state of the art" OR "mapping study")
AND ("interoperability" OR "data exchange" OR "digital thread")
AND ("FPSO" OR "naval" OR "shipbuilding" OR "offshore")
```

Filtros sugeridos:

- incluir apenas estudos com metodologia explícita de revisão
- separar revisões teóricas de estudos empíricos de implementação

## Recomendação de apresentação no artigo

Para o texto principal do artigo, recomenda-se:

1. apresentar a dimensão dos pilares;
2. resumir a estratégia de busca por pilar;
3. indicar que o conjunto completo das queries e filtros está em material suplementar;
4. referenciar a reprodução no repositório do projeto.

A seção do artigo deve destacar que a busca foi estruturada por pilares e que a triagem final foi reforçada por similaridade semântica, conforme implementado em [triagem_etapa2_semantica.py](../triagem_etapa2_semantica.py#L94-L150).

## Material de rastreio

Os resultados finais da triagem, incluindo decisões, pilares e justificativas, estão em:

- [triagem_etapa2_resultado.csv](../triagem_etapa2_resultado.csv)

A reprodução do fluxo e dos critérios executáveis está disponível em:

- [triagem_etapa2_semantica.py](../triagem_etapa2_semantica.py)
- [README.md](../README.md)

## Observação metodológica

A consulta por pilares é preferível à busca única e ampla porque preserva a coerência temática do estudo e permite distinguir artigos centrais dos artigos apenas tangenciais. Essa estrutura também facilita a redação do artigo e a justificativa da amostragem final.
