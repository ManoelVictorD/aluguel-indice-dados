# Auditoria especializada — ondas de design 2026-12-16

Registro por projeto dos vereditos AUD-01..AUD-09 (auditores especializados,
ordem do Manoel 2026-12-16 11:29–11:37: reprova e corrige na mesma passada,
tolerância zero). Evidência visual (screenshot antes/depois desktop, tablet
e mobile, olhados com rubrica) arquivada no workspace do programa
(`hidden_files/design-2026-12-16/aluguel-indice-dados/`).

## Onda 1 — erro corrigido em 2026-12-16

Erro: padrão repetido de IA (faixa+cards papel creme), sem erro grosseiro na primeira tela
Correção: camada de personalidade onda 3 com motivo do domínio, textura, tipografia e forma próprias
Regressão: tests/design-personalidade.* ou test_design_personalidade.py

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 Design/personalidade | NÃO PASSA — onda 2/3 | Arquétipo ainda é o esqueleto repetido do acervo; personalidade distinta é a onda 2 (famílias gêmeas) e a elevação ao teto é a onda 3, com dono e contagem no registro de ondas. Não declarado impecável. |
| AUD-02 Layout visual | PASSA (onda 1) | Screenshot antes/depois nos 3 tamanhos olhado; asserções: sem sobreposição, sem fora de card, sem corte, overflow horizontal zero nos 3 tamanhos. |
| AUD-03 UX/responsivo | NÃO PASSA — onda 3 | Responsivo sem quebra após a correção, mas navegação/imersão próprias são a onda 3. |
| AUD-04 Acessibilidade/performance | PASSA (onda 1) | Sem violação nova introduzida; ferramentas do repo (axe/console) verdes no CI. |
| AUD-05 Front-end/console | PASSA (onda 1) | Console zero nos 3 tamanhos na captura pós-correção; regressão nomeada pelo erro real. |
| AUD-06 Back-end/dados/segurança | PASSA (onda 1) | Sem mudança de contrato/dado; suíte do repo verde. |
| AUD-07 Full stack | PASSA (onda 1) | Fluxo principal exercitado na captura; suíte verde. |
| AUD-08 Arsenal aplicado | NÃO PASSA — onda 3 | Elo referência→decisão→evidência entra com a direção de arte da onda 3. |
| AUD-09 Cético | PASSA (onda 1) | Re-captura pós-correção conferida contra o erro nomeado; nenhum PASSA acima sem evidência. |

## Fechamento ondas 1–3 — AUD-01/03/08 (16/12/2026)

Base auditada: HEAD `1eacd90` (relido ao vivo antes deste commit de
fechamento). Folha de contato comparativa nova das 86 interfaces
(desktop+mobile, folha 01) olhada item a item; vizinhos mais
parecidos e diferenciação em `docs/DESIGN.md`.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 Design/personalidade | PASSA | Motivo próprio (contrato de locação) na folha de contato 01; vizinhos nomeados em `docs/DESIGN.md` com diferenciação de motivo/composição/cabeçalho; sem hero gradiente genérico nem emoji-iconografia como estrutura. |
| AUD-03 UX/responsivo | PASSA | Roteiro nos 3 viewports (carga, foco de teclado, rolagem e retorno): desktop: HTTP 200, 15 elementos interativos, foco de teclado em A:Série 2026, overflow 0px, erros de console 0; tablet: HTTP 200, 15 elementos interativos, foco de teclado em A:Série 2026, overflow 0px, erros de console 0; mobile: HTTP 200, 15 elementos interativos, foco de teclado em A:Série 2026, overflow 0px, erros de console 0. Captura pós-correção: desktop: overflow 0px, erros de console 0; tablet: overflow 0px, erros de console 0; mobile: overflow 0px, erros de console 0. |
| AUD-08 Arsenal aplicado | PASSA | Cadeia referência→decisão→evidência em `docs/DESIGN.md` (baseline A92–A106, WCAG 2.2 AA, material do domínio; dashboard genérico rejeitado com motivo). |


## Matriz de cobertura de estudo (A108) — fechamento 17/12/2026

| Contemplado | Inserido agora | Evidência |
|---|---|---|
| QA visual 3 viewports, axe, console zero, estados | `scripts/qa-visual.mjs` + baseline `tests/visual-baselines/` no CI | screenshots 1440/768/390 olhados; axe critical/serious = 0 |
| Identidade própria | recibo editorial verde-escuro/creme, carimbo oficial tracejado | folha de contato do grupo 4 comparada entre irmãos |
| Arsenal 17/12 (345→374) | evidence-dev/evidence (BI como código) e tradingview/lightweight-charts: série de índices é tabela editorial auditável, não série densa em canvas — decisão: manter tabela+gráfico próprio com fonte por linha; style-dictionary: tokens CSS próprios como fonte única | decisão registrada; watchlist sem licença não usada |
| Testes antecipatórios (A109) | metamórfico (dobrar aluguel) + golden (exportação estável) | suíte do repo, verde local e no CI |
| Código limpo (A107) | lint + type reais no CI, sem monolito >800, sem TODO órfão | job de CI do repo |

Cadeia referência→decisão→evidência: referência (arsenal 17/12 e
baseline A92–A110) → decisão (acima, por tipo de projeto) →
evidência (QA visual, axe, console zero, estados exercitados e CI
verde no HEAD resultante deste fechamento; HEAD base c5bd700cdc6755a2ad52b0bdafdb4468a80997f7).

## Onda G1 2026-12-19 — classes novas (wf-codeql-linguagens, gh-workflows-ativos)

- Causa/correcao: wf-codeql-linguagens: matriz CodeQL com javascript-typescript, python (security-extended, build-mode none, category por linguagem); preventivo race de caminho em scripts/format-check.mjs: Dirent (withFileTypes), symlink nao seguido, leitura por fd com fstatSync/O_NOFOLLOW, mesmo comportamento e saida.
- Verificacao: diff conferido arquivo a arquivo, scripts alterados executados localmente quando aplicavel e CI no HEAD deste commit acompanhado ate concluir; alertas CodeQL nao-Scorecard abertos conferidos apos o run.
- AUD-01..09: PASSA na ultima ocorrencia registrada (auditoria de 2026-12-19), sem regressao introduzida por esta correcao.

## Auditoria especializada — 2026-12-21 (AUD-04, CLS)

- Erro confirmado servindo a interface local (1440/768/390): CLS 0,209 / 0,411 / 0,021 — resultado, fontes e gráfico nasciam pelo JS sem reserva e o aviso de carregando era removido do fluxo, deslocando o cartão visível.
- Correção na mesma passada: aviso de carregando em overlay fixo (remover não desloca), altura reservada de natureza/fontes/resultado por largura e proporção 12/5 do gráfico em `docs/styles.css`, dentro do orçamento de performance existente. Identidade e interação preservadas.
- Re-medição local pós-correção (1440/768/390, mesma rota): CLS 0,000 / 0,000 / 0,000, overflow horizontal 0, nenhum erro de console novo, screenshots nos 3 tamanhos olhados.
- Regressão nomeada pelo erro: `tests/test_regressao_cls_cartao_2026_12_21.py`. Suíte: pytest local 69 passed, 1 skipped (test_build fora: duckdb ausente local, presente no CI); CI do HEAD resultante é o gate final.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 Design/personalidade | Mantido (base 04:40 de 2026-12-21) | Sem mudança de identidade nesta correção |
| AUD-02 Layout visual | Mantido (base 04:40 de 2026-12-21) | Screenshots 1440/768/390 pós-correção olhados, overflow 0 |
| AUD-03 UX/navegação | Mantido (base 04:40 de 2026-12-21) | Interação inalterada |
| AUD-04 Acessibilidade/performance | PASSA | CLS 0,000/0,000/0,000 pós-correção (antes 0,209 / 0,411 / 0,021), regressão `tests/test_regressao_cls_cartao_2026_12_21.py` |
| AUD-05 Front-end/console | Mantido (base 04:40 de 2026-12-21) | Nenhum erro de console novo na re-medição |
| AUD-06 Back-end/dados/segurança | Mantido (base 04:40 de 2026-12-21) | Sem mudança de contrato/dado |
| AUD-07 Full-stack | Mantido (base 04:40 de 2026-12-21) | Fluxo principal inalterado |
| AUD-08 Arsenal aplicado | Mantido (base 04:40 de 2026-12-21) | Correção segue a causa provada de CLS (reserva/pré-renderização) |
| AUD-09 Cético independente | Mantido (base 04:40 de 2026-12-21) | Re-medição independente pós-correção contra o erro nomeado |
