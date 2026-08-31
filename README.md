# Hull Data Interoperability for FPSO Projects

Este repositório reúne o código e os insumos de triagem usados para apoiar uma revisão sistemática sobre interoperabilidade de dados em projetos de casco FPSO, com foco em integrações entre SmartMarine 3D, AVEVA Marine, AVEVA E3D, OCX e padrões de troca de informação em engenharia naval e offshore.

O escopo do trabalho está alinhado ao rascunho do artigo:

- Título: Hull Data Interoperability for FPSO Projects: A Systematic Literature Review on OCX, S3D and AVEVA E3D & AVEVA Marine Integration
- Autores: Carlos Augusto Pereira e Roger Matsumoto Moreira
- Área: interoperabilidade de dados em projetos FPSO, modelagem naval, OCX, STEP AP242, digital thread e rastreabilidade técnica

O fluxo implementado combina:

- leitura de um arquivo Excel consolidado com metadados bibliográficos;
- detecção de duplicatas por título e DOI;
- classificação semântica por similaridade com âncoras dos pilares temáticos;
- exclusão de registros fora do escopo;
- exportação de um CSV com decisão, código de motivo, pilares e justificativa.

## Objetivo

O projeto foi desenvolvido para apoiar a etapa de triagem preliminar de uma revisão bibliográfica, permitindo:

- reduzir a carga de revisão manual;
- padronizar critérios de inclusão e exclusão;
- gerar um resultado reprodutível para análise documental e publicação acadêmica;
- fornecer um software de apoio para o estudo de interoperabilidade de dados em FPSO.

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

A triagem segue uma abordagem semântica baseada em embeddings e similaridade de cosseno. Os textos dos artigos são comparados com âncoras dos pilares temáticos relevantes ao estudo, como interoperabilidade, modelagem naval, padrões de troca de dados, OCX, digital thread e digital twin. A decisão final considera:

- duplicatas;
- ausência de abstract;
- termos fora do escopo;
- similaridade semântica em relação ao tema;
- revisão humana para casos ambíguos.

## Autor e repositório

- Autores do artigo: Carlos Augusto Pereira e Roger Matsumoto Moreira
- Repositório GitHub: `carlospe67/triagem`

## Citação

Este repositório foi preparado para uso em artigo acadêmico e revisão sistemática. Para citar o software no GitHub e em trabalhos de pesquisa, use os metadados do arquivo `CITATION.cff`.

Exemplo de citação em formato textual:

Pereira, C. A., & Moreira, R. M. (2026). Triagem semântica para revisão bibliográfica. GitHub. https://github.com/carlospe67/triagem

## Licença

Este projeto está licenciado sob a licença MIT. Consulte o arquivo `LICENSE` para detalhes.

## Observação para publicação acadêmica

Este repositório foi organizado para facilitar a referência em artigos de revisão bibliográfica, com documentação suficiente para reuso, reprodutibilidade e rastreabilidade do processo de triagem.
