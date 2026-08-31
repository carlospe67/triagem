# ============================================================
# TRIAGEM IA ETAPA 2 - REV.04-COPILOT
# Autor: Carlos Augusto Pereira
#
# Objetivo:
# Classificação semântica de registros bibliográficos para
# revisão sistemática sobre interoperabilidade de dados
# de casco FPSO (S3D -> OCX -> AVEVA Marine/E3D/Tribon)
#
# Saída:
# Key;Decisao;Codigo_Motivo;Pilares;Prioritario;Justificativa
#
# ============================================================

import pandas as pd
import numpy as np

from sentence_transformers import SentenceTransformer
from sentence_transformers.util import cos_sim

# ============================================================
# CONFIGURAÇÕES
# ============================================================

ARQUIVO_ENTRADA = "corpus_consolidado.xlsx"

ARQUIVO_SAIDA = "triagem_etapa2_resultado.csv"

MODELO = "sentence-transformers/all-mpnet-base-v2"

# ============================================================
# ÂNCORAS SEMÂNTICAS DOS PILARES
# ============================================================

PILARES = {

    "P1": """
    FPSO hull structure shipbuilding offshore platform
    marine engineering floating production storage offloading
    ship hull block detailed design offshore vessel
    """,

    "P2": """
    CAD interoperability BIM interoperability
    CAx integration PLM integration
    engineering data exchange
    model conversion
    engineering information exchange
    Aveva Marine SmartMarine 3D SmartPlant 3D Tribon E3D
    """,

    "P3": """
    OCX Open Class eXchange
    STEP IFC XML exchange
    ISO 10303
    ISO 15926
    engineering data standard
    product model exchange
    neutral data model
    """,

    "P4": """
    Digital Twin
    Digital Thread
    Digital Shipyard
    Industry 4.0
    Industry 5.0
    lifecycle integration
    connected engineering
    smart shipyard
    """,

    "P5": """
    systematic review
    literature review
    state of the art
    survey
    mapping study
    bibliometric review
    """
}

# ============================================================
# TERMOS EXCLUSÃO EX-02
# ============================================================

PALAVRAS_EX02 = [

    "covid",
    "pandemic",
    "health",
    "public health",
    "elderly",
    "medicine",
    "medical",
    "psychology",
    "education",
    "social science",
    "public policy"
]

# ============================================================
# TERMOS FORA DO DOMÍNIO (EX-04+)
# ============================================================

PALAVRAS_EX04 = [

    "crop production",
    "livestock",
    "animal disease",
    "clinical trial",
    "cancer treatment",
    "pharmaceutical",
    "epidemiology"
]

# ============================================================
# CARGA MODELO IA
# ============================================================

print("Carregando modelo...")

modelo = SentenceTransformer(MODELO)

print("Modelo carregado.")

# ============================================================
# EMBEDDINGS DOS PILARES
# ============================================================

embeddings_pilares = {}

for pilar, texto in PILARES.items():

    embeddings_pilares[pilar] = modelo.encode(
        texto,
        convert_to_tensor=True
    )

# ============================================================
# FUNÇÕES AUXILIARES
# ============================================================

def texto_vazio(valor):

    if pd.isna(valor):
        return True

    if str(valor).strip() == "":
        return True

    return False


def detectar_prioritario(tags):

    tags = str(tags).lower()

    prioridades = [

        "prioritario-wos05",
        "prioritario-sd03b",
        "prioritario-scopus03a"
    ]

    for p in prioridades:

        if p in tags:
            return "SIM"

    return "NAO"


def calcular_similaridade(texto):

    embedding_doc = modelo.encode(
        texto,
        convert_to_tensor=True
    )

    scores = {}

    for pilar in embeddings_pilares:

        score = float(
            cos_sim(
                embedding_doc,
                embeddings_pilares[pilar]
            )
        )

        scores[pilar] = score

    return scores


def classificar_pilares(scores):

    pilares = []

    if scores["P1"] >= 0.35:
        pilares.append("P1")

    if scores["P2"] >= 0.35:
        pilares.append("P2")

    if scores["P3"] >= 0.35:
        pilares.append("P3")

    if scores["P4"] >= 0.35:
        pilares.append("P4")

    if scores["P5"] >= 0.35:
        pilares.append("P5")

    return pilares


def justificativa_aprovado(pilares):

    return (
        f"Similaridade semântica consistente com "
        f"{','.join(pilares)}"
    )[:200]


# ============================================================
# LEITURA CSV
# ============================================================

print("Lendo CSV...")

df = pd.read_excel(
    ARQUIVO_ENTRADA
)

# ============================================================
# DETECÇÃO DUPLICATAS
# ============================================================

duplicatas = set()

vistos = {}

for _, row in df.iterrows():

    chave = (

        str(row["Title"]).strip().lower(),
        str(row["DOI"]).strip().lower()
    )

    if chave in vistos:

        duplicatas.add(row["Key"])

    else:

        vistos[chave] = row["Key"]

# ============================================================
# PROCESSAMENTO
# ============================================================

resultado = []

total = len(df)

for indice, row in df.iterrows():

    key = str(row["Key"])

    title = str(row["Title"])
    abstract = str(row["Abstract Note"])

    doi = ""
    if pd.notna(row["DOI"]):
        doi = str(row["DOI"]).strip()

    tags = row["Manual Tags"]

    prioritario = detectar_prioritario(tags)

    texto = f"{title} {abstract}"

    decisao = ""
    codigo = ""
    pilares = ""
    justificativa = ""

    texto_lower = texto.lower()

    # ========================================================
    # EX-03 DUPLICATA
    # ========================================================

    if key in duplicatas:

        decisao = "EXCLUIDO"
        codigo = "EX-03"

        justificativa = (
            "Duplicata com mesmo Title e DOI"
        )

    # ========================================================
    # EX-01 ABSTRACT VAZIO
    # ========================================================

    elif texto_vazio(abstract):

        if not texto_vazio(doi):

            decisao = "DUVIDA"
            codigo = "duvida-abstract-vazio"

            justificativa = (
                "Abstract vazio DOI presente"
            )

        else:

            scores = calcular_similaridade(title)

            pilares_temp = classificar_pilares(
                scores
            )

            if len(pilares_temp) > 0:

                decisao = "APROVADO"

                pilares = ",".join(
                    pilares_temp
                )

                justificativa = (
                    "Abstract vazio porém "
                    "título semanticamente relevante"
                )

            else:

                decisao = "EXCLUIDO"
                codigo = "EX-01"

                justificativa = (
                    "Abstract vazio sem DOI "
                    "e título insuficiente"
                )

    # ========================================================
    # EX-02
    # ========================================================

    elif any(
        palavra in texto_lower
        for palavra in PALAVRAS_EX02
    ):

        decisao = "EXCLUIDO"
        codigo = "EX-02"

        justificativa = (
            "Área fora do escopo técnico"
        )

    # ========================================================
    # EX-04+
    # ========================================================

    elif any(
        palavra in texto_lower
        for palavra in PALAVRAS_EX04
    ):

        decisao = "EXCLUIDO"
        codigo = "EX-04"

        justificativa = (
            "Domínio sem relação com "
            "interoperabilidade naval"
        )

    # ========================================================
    # CLASSIFICAÇÃO SEMÂNTICA
    # ========================================================

    else:

        scores = calcular_similaridade(texto)

        pilares_detectados = (
            classificar_pilares(scores)
        )

        score_max = max(scores.values())

        if score_max >= 0.50:

            decisao = "APROVADO"

            pilares = ",".join(
                pilares_detectados
            )

            justificativa = (
                justificativa_aprovado(
                    pilares_detectados
                )
            )

        elif score_max >= 0.35:

            decisao = "DUVIDA"

            codigo = (
                "duvida-interoperabilidade"
            )

            justificativa = (
                "Similaridade moderada, "
                "requer revisão humana"
            )

        else:

            decisao = "EXCLUIDO"

            codigo = "EX-04"

            justificativa = (
                "Baixa aderência ao tema "
                "da tese"
            )

    resultado.append([

        key,
        doi,
        decisao,
        codigo,
        pilares,
        prioritario,
        justificativa

    ])

    if indice % 100 == 0:

        print(
            f"Processado {indice}/{total}"
        )

# ============================================================
# EXPORTAÇÃO
# ============================================================

saida = pd.DataFrame(

    resultado,

    columns=[

        "Key",
        "DOI",
        "Decisao",
        "Codigo_Motivo",
        "Pilares",
        "Prioritario",
        "Justificativa"
    ]
)

saida.to_csv(

    ARQUIVO_SAIDA,

    sep=";",
    index=False,
    encoding="utf-8"
)

# ============================================================
# ESTATÍSTICAS
# ============================================================

print("\n========== RESUMO ==========")

print(
    saida["Decisao"]
    .value_counts()
)

print(
    f"\nArquivo gerado: "
    f"{ARQUIVO_SAIDA}"
)

print("============================")