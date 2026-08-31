# Hull Data Interoperability for FPSO Projects

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Research](https://img.shields.io/badge/Scope-Systematic%20Literature%20Review-0A66C2)

</div>

Este repositório reúne o código e os insumos de triagem usados para apoiar uma revisão sistemática sobre interoperabilidade de dados em projetos de casco FPSO, com foco em integrações entre SmartMarine 3D, AVEVA Marine, AVEVA E3D, OCX e padrões de troca de informação em engenharia naval e offshore.

O projeto está alinhado ao rascunho do artigo:

- Título: Hull Data Interoperability for FPSO Projects: A Systematic Literature Review on OCX, S3D and AVEVA E3D & AVEVA Marine Integration
- Autores: Carlos Augusto Pereira e Roger Matsumoto Moreira
- Área: interoperabilidade de dados, modelagem naval, OCX, STEP AP242, digital thread e rastreabilidade técnica

## Visão geral

A triagem foi implementada para automatizar a seleção inicial de registros bibliográficos com base em critérios semânticos e regras de exclusão. O fluxo combina:

- leitura de arquivo Excel com metadados bibliográficos;
- detecção de duplicatas por título e DOI;
- classificação semântica por similaridade com âncoras temáticas;
- exclusão de registros fora do escopo;
- exportação de resultado em CSV com decisão, motivo e justificativa.

## Objetivo

O propósito do projeto é apoiar a etapa preliminar de revisão bibliográfica e permitir:

- redução da carga de revisão manual;
- critérios padronizados de inclusão e exclusão;
- rastreabilidade do processo de seleção;
- reprodutibilidade para análise documental e publicação acadêmica.

## Estrutura do repositório

- `triagem_etapa2_semantica.py`: script principal de triagem;
- `corpus_consolidado.xlsx`: base bibliográfica de entrada;
- `triagem_etapa2_resultado.csv`: resultado exportado;
- `requirements.txt`: dependências do projeto;
- `CITATION.cff`: metadados de citação;
- `LICENSE`: licença MIT.

## Metodologia resumida

A triagem usa embeddings semânticos e similaridade de cosseno para comparar textos de artigos com âncoras associadas aos pilares temáticos do estudo, incluindo:

- interoperabilidade de dados;
- modelagem naval e FPSO;
- OCX e padrões de troca de informação;
- digital thread e digital twin;
- revisão bibliográfica sistemática.

A decisão final considera:

- duplicatas;
- ausência de abstract;
- termos fora do escopo;
- aderência semântica ao tema;
- revisão humana em casos ambíguos.

## Requisitos

- Python 3.10+
- pip
- acesso à internet para baixar o modelo `sentence-transformers` na primeira execução

## Instalação

```bash
python -m venv .venv
source .venv/bin/activate   # Linux/macOS
# ou
.venv\Scripts\activate      # Windows PowerShell
pip install -r requirements.txt
```

## Execução

```bash
python triagem_etapa2_semantica.py
```

O script lê `corpus_consolidado.xlsx` e gera `triagem_etapa2_resultado.csv` com as colunas:

- `Key`
- `DOI`
- `Decisao`
- `Codigo_Motivo`
- `Pilares`
- `Prioritario`
- `Justificativa`

## Dados esperados na entrada

O arquivo de entrada deve conter, no mínimo, as colunas:

- `Key`
- `Title`
- `Abstract Note`
- `DOI`
- `Manual Tags`

## Como citar

Este repositório foi preparado para uso em pesquisa acadêmica e revisão bibliográfica. O formato formal de citação está disponível em [`CITATION.cff`](CITATION.cff).

Exemplo em texto:

Pereira, C. A., & Moreira, R. M. (2026). Hull Data Interoperability for FPSO Projects: semantic triage for systematic literature review. GitHub. https://github.com/carlospe67/triagem

## Licença

Este projeto está licenciado sob a licença MIT. Consulte o arquivo [`LICENSE`](LICENSE) para detalhes.

## Observação para publicação acadêmica

O repositório foi organizado para facilitar a referência em artigos, relatórios de pesquisa e trabalhos de revisão sistemática, com documentação suficiente para reuso, rastreabilidade e reprodutibilidade do processo de triagem.
