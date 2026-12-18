"""Prepara as candidaturas do TSE (RJ: 2016, 2020 e 2024) para publicação no MVP.

O script só protege dados pessoais. Ele não filtra linhas nem escolhe as colunas
da análise: essas etapas ficam no notebook, onde são justificadas.

- Remove nomes, CPF, e-mail, número de urna, CNPJ de campanha, números de
  processo e município de nascimento.
- Troca SQ_CANDIDATO por id_candidatura e o título eleitoral por id_pessoa.
  São códigos sequenciais; a mesma pessoa recebe o mesmo id_pessoa nos três anos.
- Troca a data de nascimento pela idade, em anos completos, no dia da eleição.

Origem: https://cdn.tse.jus.br/estatistica/sead/odsele/consulta_cand/consulta_cand_AAAA.zip
(arquivo consulta_cand_AAAA_RJ.csv de dentro de cada zip).

Uso: python preparar_base.py <pasta com os CSV do TSE> <pasta de saída>
"""
import hashlib
import sys
from pathlib import Path

import pandas as pd

ANOS = (2016, 2020, 2024)
COLUNAS_REMOVIDAS = [
    "NM_CANDIDATO", "NM_URNA_CANDIDATO", "NM_SOCIAL_CANDIDATO", "NR_CPF_CANDIDATO",
    "NM_EMAIL", "DS_EMAIL", "NR_CANDIDATO", "NR_CNPJ_CANDIDATO", "NR_PROCESSO",
    "NR_PROTOCOLO_CANDIDATURA", "SQ_SUBSTITUIDO", "CD_MUNICIPIO_NASCIMENTO",
    "NM_MUNICIPIO_NASCIMENTO",
]
TITULO_VALIDO = r"\d{12}"


def ler_tse(pasta, ano):
    """Lê o CSV original do TSE sem converter tipos (tudo como texto)."""
    caminho = Path(pasta) / f"consulta_cand_{ano}_RJ.csv"
    return pd.read_csv(caminho, sep=";", encoding="latin-1", dtype=str), caminho


def sha256(caminho):
    """Calcula o SHA-256 do arquivo, para registrar a versão exata usada."""
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def idade_em_anos(nascimento, referencia):
    """Idade em anos completos na data de referência (vazia se a data for inválida)."""
    anos = referencia.dt.year - nascimento.dt.year
    antes_do_aniversario = (referencia.dt.month < nascimento.dt.month) | (
        (referencia.dt.month == nascimento.dt.month) & (referencia.dt.day < nascimento.dt.day)
    )
    return (anos - antes_do_aniversario.astype("Int64")).astype("Int64")


def main(pasta_origem, pasta_saida):
    bases, caminhos = {}, {}
    for ano in ANOS:
        bases[ano], caminhos[ano] = ler_tse(pasta_origem, ano)

    titulos = pd.concat([b["NR_TITULO_ELEITORAL_CANDIDATO"] for b in bases.values()])
    titulos_validos = sorted(titulos[titulos.str.fullmatch(TITULO_VALIDO, na=False)].unique())
    mapa_pessoa = {t: i for i, t in enumerate(titulos_validos, start=1)}

    pares = sorted({(ano, sq) for ano, b in bases.items() for sq in b["SQ_CANDIDATO"].unique()})
    mapa_candidatura = {par: i for i, par in enumerate(pares, start=1)}

    Path(pasta_saida).mkdir(parents=True, exist_ok=True)
    print("ano | linhas | colunas antes -> depois | títulos inválidos | datas inválidas | DT_GERACAO | SHA-256 do CSV original")
    for ano, base in bases.items():
        saida = base.copy()
        nascimento = pd.to_datetime(saida["DT_NASCIMENTO"], format="%d/%m/%Y", errors="coerce")
        eleicao = pd.to_datetime(saida["DT_ELEICAO"], format="%d/%m/%Y", errors="coerce")
        saida["SQ_CANDIDATO"] = [mapa_candidatura[(ano, sq)] for sq in saida["SQ_CANDIDATO"]]
        saida["NR_TITULO_ELEITORAL_CANDIDATO"] = saida["NR_TITULO_ELEITORAL_CANDIDATO"].map(mapa_pessoa).astype("Int64")
        saida["DT_NASCIMENTO"] = idade_em_anos(nascimento, eleicao)
        saida = saida.rename(columns={
            "SQ_CANDIDATO": "id_candidatura",
            "NR_TITULO_ELEITORAL_CANDIDATO": "id_pessoa",
            "DT_NASCIMENTO": "idade_eleicao",
        })
        saida = saida.drop(columns=[c for c in COLUNAS_REMOVIDAS if c in saida.columns])
        destino = Path(pasta_saida) / f"candidaturas_rj_{ano}.csv"
        saida.to_csv(destino, index=False, encoding="utf-8")
        print(
            f"{ano} | {len(base)} | {base.shape[1]} -> {saida.shape[1]} | "
            f"{saida['id_pessoa'].isna().sum()} | {saida['idade_eleicao'].isna().sum()} | "
            f"{base['DT_GERACAO'].iloc[0]} {base['HH_GERACAO'].iloc[0]} | {sha256(caminhos[ano])}"
        )
    print("Pessoas distintas (títulos válidos):", len(mapa_pessoa), "| candidaturas:", len(mapa_candidatura))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
