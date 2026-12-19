"""Relatório estático (report/index.html) gerado das métricas, sem JS."""

from __future__ import annotations

import html
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]


def _brl(v) -> str:
    if v is None:
        return "—"
    return "R$ " + f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def render() -> Path:
    m = json.loads((RAIZ / "data/processed/metricas.json").read_text("utf-8"))
    a = m["agregados"]
    ex = a["exemplo_2000"]
    linhas = "".join(
        "<tr>"
        f"<td>{html.escape(s['rotulo'])}</td>"
        f"<td>{_brl(s['aluguel_mensal'])}</td>"
        f"<td>{_brl(s['novo_aluguel_igpm'])}</td>"
        f"<td>{_brl(s['novo_aluguel_ipca'])}</td>"
        f"<td>{_brl(s['novo_aluguel_ivar'])}</td>"
        f"<td><strong>{_brl(s['diferenca_igpm_ipca_mensal'])}</strong></td>"
        "</tr>"
        for s in m["simulacoes"]
    )
    cesta = "".join(
        "<tr>"
        f"<td>{html.escape(c['mes'])}</td>"
        f"<td>{c['meses_cesta_nova_no_acumulado']} de 12</td>"
        f"<td>{c['peso_efetivo_aluguel_pct']:.2f}%</td>"
        f"<td>+{c['contribuicao_extra_pp']:.4f} p.p.</td></tr>"
        for c in m["projecao_nova_cesta_2027"]
    )
    doc = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'sha256-oBzeLkqWzEgieXlmBACzSCCEEFAGMGgpPidXKffhiqU='; img-src 'self' data:; base-uri 'none'; form-action 'none'">
<title>Aluguel Índice Dados — relatório</title>
<style>
body{{font-family:Georgia,serif;background:#faf6ee;color:#22301f;margin:0}}
header{{background:#1e4d3b;color:#faf6ee;padding:2.5rem 1.25rem}}
header h1{{margin:0;font-size:2.2rem}} header h1 span{{color:#e8b04b}}
main{{max-width:64rem;margin:0 auto;padding:1.5rem 1.25rem 3rem}}
table{{border-collapse:collapse;width:100%;font-size:.9rem;margin:1rem 0;background:#fffdf6}}
th{{background:#1e4d3b;color:#fff;text-align:left;padding:.5rem}}
td{{border-bottom:1px solid #ddd2b8;padding:.45rem .5rem}}
.kpis{{display:flex;gap:1rem;flex-wrap:wrap}}
.kpi{{border:2px solid #1e4d3b;padding:1rem;min-width:10rem;background:#fffdf6}}
.kpi b{{font-size:1.7rem;display:block}}
.aviso{{border-left:6px solid #c8552e;background:#fdf1ea;padding:1rem}}
</style>
</head>
<body>
<header><h1>Aluguel <span>Índice Dados</span></h1>
<p>Reajuste de dezembro/2026: IGP-M 6,26% (FGV, 27/11/2026) × IPCA
4,82% (IBGE, 11/12/2026) × IVAR 4,68% (FGV). Foto de
{html.escape(m["gerado_em"])}; contratos sintéticos declarados; meses
sem fonte oficial nascem vazios e editáveis, nunca inventados.</p></header>
<main>
<section class="kpis">
<div class="kpi"><b>{_brl(ex["diferenca_igpm_ipca_mensal"])}</b>diferença
IGP-M × IPCA por mês num aluguel de R$ 2.000</div>
<div class="kpi"><b>{_brl(ex["diferenca_igpm_ipca_12_meses"])}</b>a mesma
diferença em 12 meses</div>
<div class="kpi"><b>{_brl(ex["novo_aluguel_ivar"])}</b>novo aluguel do
exemplo pelo IVAR, o menor dos três em dezembro/2026</div>
<div class="kpi"><b>{a["linhas_a_verificar_editaveis"]}</b>linhas da série
2026 sem fonte registrada, vazias e editáveis</div>
</section>
<h2>Contratos sintéticos no aniversário de dezembro/2026</h2>
<table><thead><tr><th>Cenário</th><th>Aluguel atual</th><th>IGP-M 6,26%</th>
<th>IPCA 4,82%</th><th>IVAR 4,68%</th><th>Diferença IGP-M − IPCA/mês</th>
</tr></thead><tbody>{linhas}</tbody></table>
<h2>Nova cesta do IPCA em 2027: efeito gradual no acumulado</h2>
<p>Peso do aluguel de 3,85% para 4,64% a partir de janeiro/2027,
entrando um mês por vez no acumulado de 12 meses. Contribuição extra
estimada com variação anual assumida do aluguel de 4,68% (premissa
editável, não previsão).</p>
<table><thead><tr><th>Mês de fechamento do acumulado</th>
<th>Meses de cesta nova</th><th>Peso efetivo do aluguel</th>
<th>Contribuição extra estimada</th></tr></thead>
<tbody>{cesta}</tbody></table>
<div class="aviso"><h3>Leitura honesta</h3>
<p>Só dezembro/2026 tem acumulado oficial neste dataset, com fonte e
data. Janeiro a novembro/2026 estão vazios de propósito: preencha com
o acumulado oficial do seu mês de aniversário antes de usar. Índice,
defasagem e troca valem o que está na cláusula do contrato.</p></div>
<p>Dataset v{html.escape(m["versao"])} · gerado em
{html.escape(m["gerado_em"])} · reproduzível com
<code>python scripts/build_dataset.py</code>.</p>
</main>
</body>
</html>
"""
    destino = RAIZ / "report" / "index.html"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(doc, encoding="utf-8")
    return destino
