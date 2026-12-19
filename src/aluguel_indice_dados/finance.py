"""Cálculo do reajuste de aluguel nos três índices e projeção da cesta.

Regras de honestidade do projeto:
- Só dezembro/2026 tem acumulado oficial registrado (IGP-M 6,26% FGV
  27/11/2026; IPCA 4,82% IBGE 11/12/2026; IVAR 4,68% FGV). Mês sem
  fonte nasce vazio e editável — valor digitado nunca vira "oficial".
- A projeção da nova cesta do IPCA (peso do aluguel 3,85% -> 4,64% a
  partir de janeiro/2027) é um modelo simplificado e declarado: o peso
  efetivo do aluguel no acumulado de 12 meses sobe um mês por vez.
"""

from __future__ import annotations

import csv
import io
import json
import math

INDICES = ("IGP-M", "IPCA", "IVAR")
# Dezembro/2026 — acumulado de 12 meses, fonte e data em data/raw/fontes.csv.
DEZEMBRO_2026 = {"IGP-M": 6.26, "IPCA": 4.82, "IVAR": 4.68}
PESO_CESTA_ATUAL_PCT = 3.85
PESO_NOVA_CESTA_PCT = 4.64


def _validar_numero(valor, nome: str, minimo: float, maximo: float) -> float:
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise ValueError(f"{nome}: não é número")
    numero = float(valor)
    if not math.isfinite(numero) or not minimo <= numero <= maximo:
        raise ValueError(f"{nome}: fora de [{minimo}, {maximo}]: {numero}")
    return numero


def reajuste(aluguel_mensal: float, acumulado_12m_pct: float) -> dict:
    """Novo aluguel após aplicar o acumulado de 12 meses do índice."""
    aluguel = _validar_numero(aluguel_mensal, "aluguel_mensal", 0, 10_000_000)
    pct = _validar_numero(acumulado_12m_pct, "acumulado_12m_pct", -50, 200)
    aumento = round(aluguel * pct / 100, 2)
    novo = round(aluguel + aumento, 2)
    return {
        "aluguel_atual": round(aluguel, 2),
        "acumulado_12m_pct": pct,
        "aumento_mensal": aumento,
        "novo_aluguel": novo,
        "custo_12_meses": round(novo * 12, 2),
        "aumento_12_meses": round(aumento * 12, 2),
    }


def comparar_indices(aluguel_mensal: float, acumulados: dict) -> dict:
    """Simula o mesmo contrato nos três índices e mede as diferenças.

    `acumulados` mapeia índice -> acumulado de 12 meses em % (ou None
    quando o mês não tem fonte registrada e nada foi digitado).
    """
    if not isinstance(acumulados, dict):
        raise ValueError("acumulados: esperado dict índice -> %")
    desconhecidos = set(acumulados) - set(INDICES)
    if desconhecidos:
        raise ValueError(f"índices desconhecidos: {sorted(desconhecidos)}")
    por_indice = {}
    for indice in INDICES:
        valor = acumulados.get(indice)
        por_indice[indice] = None if valor is None else reajuste(aluguel_mensal, valor)
    presentes = {k: v for k, v in por_indice.items() if v is not None}
    diferencas = {}
    chaves = list(presentes)
    for i, a in enumerate(chaves):
        for b in chaves[i + 1 :]:
            diferencas[f"{a} - {b}"] = {
                "diferenca_mensal": round(presentes[a]["novo_aluguel"] - presentes[b]["novo_aluguel"], 2),
                "diferenca_12_meses": round(presentes[a]["custo_12_meses"] - presentes[b]["custo_12_meses"], 2),
                "diferenca_pp": round(presentes[a]["acumulado_12m_pct"] - presentes[b]["acumulado_12m_pct"], 2),
            }
    menor = min(presentes, key=lambda k: presentes[k]["novo_aluguel"], default=None)
    maior = max(presentes, key=lambda k: presentes[k]["novo_aluguel"], default=None)
    return {
        "aluguel_atual": round(_validar_numero(aluguel_mensal, "aluguel_mensal", 0, 10_000_000), 2),
        "por_indice": por_indice,
        "diferencas": diferencas,
        "menor_indice": menor,
        "maior_indice": maior,
    }


def projecao_nova_cesta(
    variacao_aluguel_anual_pct: float = 4.68,
    peso_atual_pct: float = PESO_CESTA_ATUAL_PCT,
    peso_novo_pct: float = PESO_NOVA_CESTA_PCT,
) -> list[dict]:
    """Efeito gradual da nova cesta do IPCA ao longo de 2027.

    Modelo simplificado declarado: a nova cesta vale a partir de
    janeiro/2027, então o acumulado de 12 meses que fecha no mês m de
    2027 carrega m meses com o peso novo e 12-m com o peso antigo. O
    peso efetivo do aluguel no acumulado é a média ponderada; a
    contribuição extra estimada é (peso efetivo - peso antigo) aplicado
    à variação anual assumida do aluguel (premissa editável, não
    previsão). Em dezembro/2027 o acumulado já é 100% cesta nova.
    """
    variacao = _validar_numero(variacao_aluguel_anual_pct, "variacao_aluguel_anual_pct", -50, 200)
    antigo = _validar_numero(peso_atual_pct, "peso_atual_pct", 0, 100)
    novo = _validar_numero(peso_novo_pct, "peso_novo_pct", 0, 100)
    meses = []
    for m in range(1, 13):
        peso_efetivo = ((12 - m) * antigo + m * novo) / 12
        meses.append(
            {
                "mes": f"2027-{m:02d}",
                "meses_cesta_nova_no_acumulado": m,
                "peso_efetivo_aluguel_pct": round(peso_efetivo, 4),
                "contribuicao_extra_pp": round((peso_efetivo - antigo) / 100 * variacao, 4),
            }
        )
    return meses


def _celula_segura(valor) -> str:
    texto = "" if valor is None else str(valor)
    if texto[:1] in ("=", "+", "-", "@", "\t", "\r"):
        return "'" + texto
    return texto


def exportar_csv(comparacao: dict, mes_aniversario: str = "2026-12") -> str:
    saida = io.StringIO()
    w = csv.writer(saida, lineterminator="\n")
    w.writerow(
        [
            "mes_aniversario",
            "indice",
            "acumulado_12m_pct",
            "aluguel_atual",
            "aumento_mensal",
            "novo_aluguel",
            "custo_12_meses",
        ]
    )
    for indice in INDICES:
        r = comparacao["por_indice"][indice]
        if r is None:
            w.writerow(
                [
                    _celula_segura(mes_aniversario),
                    indice,
                    "sem fonte registrada",
                    comparacao["aluguel_atual"],
                    "",
                    "",
                    "",
                ]
            )
        else:
            w.writerow(
                [
                    _celula_segura(mes_aniversario),
                    indice,
                    r["acumulado_12m_pct"],
                    r["aluguel_atual"],
                    r["aumento_mensal"],
                    r["novo_aluguel"],
                    r["custo_12_meses"],
                ]
            )
    return saida.getvalue()


def exportar_json(comparacao: dict, mes_aniversario: str = "2026-12") -> str:
    return json.dumps({"mes_aniversario": mes_aniversario, **comparacao}, ensure_ascii=False, indent=2) + "\n"


def _brl(valor: float) -> str:
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def exportar_texto(comparacao: dict, mes_aniversario: str = "2026-12") -> str:
    linhas = [
        f"Reajuste de aluguel — aniversário {mes_aniversario}",
        f"Aluguel atual: {_brl(comparacao['aluguel_atual'])}",
    ]
    for indice in INDICES:
        r = comparacao["por_indice"][indice]
        if r is None:
            linhas.append(f"{indice}: sem acumulado com fonte registrada para este mês (preencha com o valor oficial).")
        else:
            linhas.append(
                f"{indice} ({r['acumulado_12m_pct']:.2f}% em 12 meses): "
                f"novo aluguel {_brl(r['novo_aluguel'])} "
                f"(+{_brl(r['aumento_mensal'])}/mês, "
                f"+{_brl(r['aumento_12_meses'])} em 12 meses)."
            )
    for nome, d in comparacao["diferencas"].items():
        linhas.append(
            f"Diferença {nome}: {_brl(d['diferenca_mensal'])}/mês ({_brl(d['diferenca_12_meses'])} em 12 meses)."
        )
    linhas.append("Confira índice, mês de aniversário e defasagem na cláusula do contrato antes de decidir.")
    return "\n".join(linhas) + "\n"
