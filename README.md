# Triagem semântica para revisão bibliográfica

Este repositório contém o código usado para classificar registros bibliográficos em uma revisão sistemática sobre interoperabilidade de dados em projetos de casco FPSO, com foco em interoperabilidade entre modelos, padrões e sistemas de engenharia.

O fluxo implementado combina:

- leitura de um arquivo Excel consolidado com metadados bibliográficos;
- detecção de duplicatas por título e DOI;
- classificação semântica por similaridade com âncoras dos pilares temáticos;
- exclusão de registros fora do escopo;
- exportação de um CSV com decisão, código de motivo, pilares e justificativa.

## Objetivo

O projeto foi desenvolvido para apoiar uma revisão bibliográfica e uma triagem inicial de artigos, permitindo:

- reduzir a carga de revisão manual;
- padronizar critérios de inclusão/exclusão;
- gerar resultado reprodutível para análise documental e publicação acadêmica.

## Estrutura do repositório

- `triagem_etapa2_semantica.py`: script principal de processamento;
- `corpus_consolidado.xlsx`: base bibliográfica de entrada;
- `triagem_etapa2_resultado.csv`: arquivo de saída com os resultados da triagem;
- `requirements.txt`: dependências do projeto;
- `CITATION.cff`: metadados para citação no GitHub e em artigos;
- `LICENSE`: licença MIT.

## Requisitos

- Python 3.10+
- pip
- acesso à internet para baixar o modelo sentence-transformers na primeira execução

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

O script lê o arquivo `corpus_consolidado.xlsx` e gera `triagem_etapa2_resultado.csv` com as colunas:

- Key
- DOI
- Decisao
- Codigo_Motivo
- Pilares
- Prioritario
- Justificativa

## Dados esperados na entrada

O arquivo Excel de entrada deve conter, no mínimo, as colunas:

- Key
- Title
- Abstract Note
- DOI
- Manual Tags

## Metodologia resumida

A triagem segue uma abordagem semântica baseada em embeddings e similaridade de cosseno. Os textos dos artigos são comparados com âncoras dos pilares temáticos relevantes ao estudo, como interoperabilidade, modelagem naval, padrões de troca de dados e digital twin. A decisão final considera:

- duplicatas;
- ausência de abstract;
- termos fora do escopo;
- similaridade semântica em relação ao tema;
- revisão humana para casos ambíguos.

## Autor e repositório

- Autor principal: Carlos Augusto Pereira
- Repositório GitHub: `carlospe67/triagem`

## Citação

Se este código for usado em um artigo ou projeto acadêmico, favor citar o repositório conforme o arquivo `CITATION.cff`.

## Licença

Este projeto está licenciado sob a licença MIT. Consulte o arquivo `LICENSE` para detalhes.

## Observação para publicação acadêmica

Este repositório foi organizado para facilitar a referência em artigos de revisão bibliográfica e pesquisa aplicada, com documentação suficiente para reuso, reprodutibilidade e rastreabilidade do processo de triagem.
