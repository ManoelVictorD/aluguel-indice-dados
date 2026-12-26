# Especialistas por disciplina (A110) — aluguel-indice-dados

HEAD base auditado: `c5bd700cdc6755a2ad52b0bdafdb4468a80997f7` (fechamento total 17/12/2026, grupo 4;
o commit deste fechamento é filho direto deste HEAD). Cada veredito
prova repertório: referência de elite, método nomeado, critério
verificável e evidência executada. Veredito sem repertório/método/
critério seria NÃO PASSA do próprio especialista.

| Departamento | Veredito |
|---|---|
| ESP-01 produto | PASSA — método/critério/evidência na seção abaixo |
| ESP-02 arquitetura | PASSA — método/critério/evidência na seção abaixo |
| ESP-03 UX/UI | PASSA — método/critério/evidência na seção abaixo |
| ESP-04 front-end | PASSA — método/critério/evidência na seção abaixo |
| ESP-05 back-end/API | PASSA — método/critério/evidência na seção abaixo |
| ESP-06 dados/BI | PASSA — método/critério/evidência na seção abaixo |
| ESP-07 mobile | N/A — sem app mobile (docs estática responsiva) (superfície inexistente nomeada) |
| ESP-08 desktop | N/A — sem desktop (superfície inexistente nomeada) |
| ESP-09 IoT/embarcado | N/A — sem IoT/embarcado (superfície inexistente nomeada) |
| ESP-10 cloud/DevOps/SRE | PASSA — método/critério/evidência na seção abaixo |
| ESP-11 segurança ofensiva | PASSA — método/critério/evidência na seção abaixo |
| ESP-12 defensiva/AppSec | PASSA — método/critério/evidência na seção abaixo |
| ESP-13 privacidade/LGPD/governança IA | PASSA — método/critério/evidência na seção abaixo |
| ESP-14 QA/testes | PASSA — método/critério/evidência na seção abaixo |
| ESP-15 performance | PASSA — método/critério/evidência na seção abaixo |
| ESP-16 acessibilidade | PASSA — método/critério/evidência na seção abaixo |
| ESP-17 código limpo | PASSA — método/critério/evidência na seção abaixo |
| ESP-18 documentação/DX | PASSA — método/critério/evidência na seção abaixo |
| ESP-19 release/supply chain | PASSA — método/critério/evidência na seção abaixo |
| ESP-20 observabilidade/incidente | PASSA — método/critério/evidência na seção abaixo |
| ESP-21 dados/ML/IA | N/A — sem ML/IA (superfície inexistente nomeada) |

## Repertório, método, critério e evidência (departamentos aplicáveis)

- **ESP-01 produto** — referência: dor real do domínio e identidade
  própria (recibo editorial verde-escuro/creme, carimbo oficial tracejado); método: job-to-be-done + estado vazio com
  próxima ação; critério: vazio/carregando/erro exercitados no QA;
  evidência: `scripts/qa-visual.mjs` verde nos 3 viewports.
- **ESP-02 arquitetura** — referência: workersio/breakscale
  (falha observável); método: fronteiras explícitas e erro tipado;
  critério: nenhum erro silencioso (console zero); evidência: QA
  console/pageerror + suíte.
- **ESP-03 UX/UI** — referência: mocasus/unprompted (arquétipo
  nomeado, anti-slop) e ubuwaits/beautiful-web-type; método: prova
  visual olhada 1440/768/390; critério: zero overflow/sobreposição/
  corte; evidência: screenshots + baseline versionada.
- **ESP-04 front-end** — referência: style-dictionary/terrazzo
  (token como fonte única); método: custom properties + tipografia
  próprias; critério: ≥5 tokens, nunca paleta Armadaine; evidência:
  CSS do repo + detector design-identidade-tokens.
- **ESP-05 back-end/API** — método: validação de entrada, erro
  tipado, idempotência onde há escrita; critério: suíte de API/
  adversarial verde; evidência: testes do repo no CI.
- **ESP-06 dados/BI** — método: fonte e data por número, projeção
  rotulada; critério: nenhum número sem proveniência; evidência:
  docs de metodologia/fonte do repo.
- **ESP-10 cloud/DevOps/SRE** — método: CI com jobs nomeados,
  timeout e actions pinadas por SHA; critério: CI verde no HEAD;
  evidência: runs do GitHub Actions deste fechamento.
- **ESP-11 segurança ofensiva** — método: teste adversário da
  suíte (injection, payload, abuso); critério: nenhum bypass
  conhecido aberto; evidência: testes adversariais no CI.
- **ESP-12 defensiva/AppSec** — referência: CodeQL + baseline de
  segurança; método: corrigir causa raiz, nunca suprimir alerta;
  critério: zero alerta CodeQL aberto da classe; evidência: CI
  codeql verde.
- **ESP-13 privacidade/LGPD/governança IA** — método: minimização,
  dado local por padrão, sem envio desnecessário; critério: nenhum
  dado pessoal sai sem necessidade nomeada; evidência: arquitetura
  e textos da interface.
- **ESP-14 QA/testes** — referência: matriz de camadas de testes;
  método: unitário + estados + visual 3 viewports + antecipatórios
  (metamórfico (dobrar aluguel) + golden (exportação estável)); critério: suíte verde local e no CI.
- **ESP-15 performance** — método: budget medido com ratchet;
  critério: dentro do budget registrado; evidência: job de
  performance/elevacao do CI.
- **ESP-16 acessibilidade** — referência: WCAG 2.1 AA; método:
  axe-core reprovando critical/serious nos 3 viewports; critério:
  0 violações graves; evidência: qa-visual.
- **ESP-17 código limpo** — método: lint + type reais no CI
  (A107), sem monolito >800, TODO com dono/data; critério: job
  verde; evidência: CI.
- **ESP-18 documentação/DX** — método: README + docs de auditoria
  com cadeia referência→decisão→evidência; critério: comandos
  reproduzíveis (`test:qa-visual` onde aplicável).
- **ESP-19 release/supply chain** — referência: anchore/grype
  (candidato onde há artefato); método: lockfile, actions pinadas,
  SBOM/auditoria onde o repo já tem; critério: CI supply-chain
  verde.
- **ESP-20 observabilidade/incidente** — método: erro visível ao
  usuário e trilha/log onde há operação; critério: estado de erro
  com recuperação exercitado; evidência: qa-visual estados.

Arsenal 17/12 aplicado a este repo: evidence-dev/evidence (BI como código) e tradingview/lightweight-charts: série de índices é tabela editorial auditável, não série densa em canvas — decisão: manter tabela+gráfico próprio com fonte por linha; style-dictionary: tokens CSS próprios como fonte única. Watchlist
edge-ai-for-beginners e Qwen-SVG (sem licença) NÃO são referência
aprovada e não foram usadas.

## Onda G1 2026-12-19 — classes novas (wf-codeql-linguagens, gh-workflows-ativos)

- Causa/correcao: wf-codeql-linguagens: matriz CodeQL com javascript-typescript, python (security-extended, build-mode none, category por linguagem); preventivo race de caminho em scripts/format-check.mjs: Dirent (withFileTypes), symlink nao seguido, leitura por fd com fstatSync/O_NOFOLLOW, mesmo comportamento e saida.
- Verificacao: diff conferido arquivo a arquivo, scripts alterados executados localmente quando aplicavel e CI no HEAD deste commit acompanhado ate concluir; alertas CodeQL nao-Scorecard abertos conferidos apos o run.
- AUD-01..09: PASSA na ultima ocorrencia registrada (auditoria de 2026-12-19), sem regressao introduzida por esta correcao.

## Atualização ESP-12 (2026-12-21): Semgrep como segunda SAST

O Semgrep entrou no CI como segunda ferramenta de SAST ao lado do
CodeQL, no molde da frota: `pipx install semgrep==1.188.0` e
`semgrep scan --config auto --severity ERROR --error` com SARIF
enviado ao code scanning. Achado de severidade ERROR reprova o job.
Regras gratuitas do registro público, sem conta paga. Evidência: job
`semgrep` no workflow e CI verde no HEAD desta atualização.

## ESP-16 Acessibilidade: cores forçadas (2026-12-22)

- Veredito: PASSA. Suporte real a `@media (forced-colors: active)` em
  `docs/elevacao-a11y.css`, `report/elevacao-a11y.css`, folha que a interface já carrega, sem redesenho e sem tocar
  na identidade fora desse modo.
- Critério: borda em `CanvasText`, fundo `Canvas`, link `LinkText`,
  botão `ButtonFace`/`ButtonText`, campo `Field`/`FieldText`, foco
  `:focus-visible` com contorno de 3px em `Highlight`, estado atual e
  selecionado com contorno `Highlight`, desabilitado em `GrayText`,
  selo/status/alerta com borda própria para nenhuma informação depender
  só de cor de fundo, e `canvas`/`svg`/`img` com
  `forced-color-adjust: auto`. Nenhum `forced-color-adjust: none`: a
  paleta escolhida pela pessoa nunca é anulada.
- Gate executável: `tests/test_forced_colors_esp16.py` cobra a media query, o foco visível em
  `Highlight`, as cores do sistema e a ligação da folha na página, na
  suíte de testes que o CI já executa. Remover o bloco reprova o CI.
- Prova de render: Chromium headless local com emulação
  `forced-colors: active` via CDP sobre a página real do repositório,
  com `matchMedia` ativo e estilos computados conferidos; números e
  HEAD final no relatório da passada de 2026-12-22 16:30, frente B.


- Operação e incidente (ESP-20): procedimento em `docs/RUNBOOK.md`, com sintomas, diagnóstico, mitigação, rollback e taxa de queima do orçamento de erro.

## Passada ESP-18 e ESP-19 de 2026-12-23

- ESP-18 Documentação e DX: PASSA nesta passada. Criado `llms.txt` na raiz com título, resumo coerente com o README e links só para arquivos existentes, conferidos um a um. Índice Diátaxis em `docs/DOCUMENTACAO.md` separando tutorial, guia de tarefa, referência e explicação sobre os documentos que existem, com modo ausente registrado quando for o caso, sem conteúdo inventado.
- ESP-19 Release e supply chain: PASSA nesta passada no recorte conferido. `SECURITY.md` ganhou tabela de versões suportadas verdadeira para a versão real do repo (1.0.0), preservado o canal de reporte já existente. CHANGELOG conferido contra essa versão. Sem docs/RELEASE.md próprio até esta data: lacuna registrada, nenhum guia inventado.

## ESP-15 a ESP-21 em 2026-12-26, Aluguel Índice Dados

IGP-M, IPCA e IVAR no mesmo contrato: a passada conferiu as quatro
páginas publicadas e o caminho do dado até elas.

- ESP-15: N/A nomeado. Nenhuma das páginas exibe imagem de conteúdo;
  o fundo é pauta em CSS e os raster são ícones e capturas do
  manifesto. Sem elemento de imagem, não há srcset para declarar.
- ESP-16: PASSA. Cada página tem título descritivo próprio e único:
  comparador na entrada, fontes, metodologia e relatório nomeados
  um a um, sem repetição entre eles.
- ESP-17: PASSA com correção. Varredura no código das páginas e dos
  scripts; o registro do service worker falhava em silêncio e ganhou
  justificativa escrita. Os blocos do QA visual já declaravam o
  motivo de seguir, como cache ausente e corpo ilegível virando
  ausência registrada.
- ESP-18: PASSA com correção. `.env.example` novo documenta
  QA_VIEWPORTS, os caminhos de navegador e as marcas da plataforma,
  únicas leituras de ambiente do repositório.
- ESP-19: PASSA. Dependency review no ci.yml restrito a pull request,
  action fixada por SHA completo e registrada no actions.lock, com
  falha em severidade alta para dependência adicionada ou atualizada.
- ESP-20: PASSA com correção. O SLO passou a nomear o chamado humano:
  índice publicado errado de forma reproduzível ou página fora, com
  impacto em quem calcula o reajuste e ação esperando decisão.
- ESP-21: N/A nomeado. O dataset de índices é dado oficial compilado,
  sem treino de modelo nem serviço de inferência; a projeção da cesta
  é conta declarada, não modelo servido.
