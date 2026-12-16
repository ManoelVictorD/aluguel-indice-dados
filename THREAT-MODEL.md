# Threat Model — aluguel-indice-dados

## Ativos

- Integridade dos números publicados: um acumulado errado muda a
  negociação do contrato inteiro.
- Privacidade do visitante: aluguel informado na demo nunca sai do
  navegador (sem backend, sem coleta, exportação local via Blob).
- Credibilidade do autor (portfólio público), conta GitHub e CI.

## Superfícies

1. **Demo estática** (Pages): entradas numéricas locais; exportação
   CSV/JSON/texto gerada no cliente.
2. **CSVs de entrada**: tratados como não confiáveis no build.
3. **Dependências Python** (duckdb, polars, pyarrow) e **actions**.

## Ameaças e mitigações (OWASP Top 10:2025)

| Categoria | Avaliação | Mitigação |
|---|---|---|
| A01 Broken Access Control | N/A — sem backend/contas | Demo somente leitura, cálculo local |
| A02 Cryptographic Failures | Baixo | HTTPS do Pages; nenhum dado sensível coletado |
| A03 Injection | CSV hostil / fórmula na exportação / XSS | Validação estrita, neutralização de fórmula no CSV exportado, DOM via textContent, fuzzing (A46) |
| A04 Insecure Design | Simulação virar "fato oficial" | Trava estrutural: oficial só com fonte+data; mês sem fonte vazio e editável; valor digitado rotulado simulação |
| A05 Security Misconfiguration | Headers do Pages | CSP via meta (sem frame-ancestors, A39), frame-buster, security.txt (A50) |
| A06 Vulnerable Components | Dependências/actions | pip-audit, Trivy, Dependabot com cooldown, Socket, SBOM, SHA pins + actions.lock, Scorecard |
| A07 Auth Failures | N/A | Sem autenticação |
| A08 Software/Data Integrity | Build adulterado | CI reconstrói e compara `metricas.json`; hashes SHA-256 dos CSVs brutos |
| A49 canary | Plantado em 16/12/2026: https://70mx501to7ra8awts9ogzmkcs.canarytokens.com/ | `canary-trava.yml` confere a URL https aqui e no README; nunca acessar a URL |
| A10 SSRF | N/A | Nenhuma requisição a partir de entrada do usuário |

## Cobertura A57–A64

- **A57 — catálogo autoritativo:** superfícies mapeadas contra OWASP
  Top 10:2025 (tabela acima) e catálogo de ameaças do lote: injeção de
  CSV/fórmula (inclusive espaço líder, rejeitado), XSS na demo
  (textContent, sem innerHTML), série oficial inventada (trava
  fonte+data), dependência comprometida e action adulterada. Gap
  nomeado sem cobertura absoluta declarada; canário A49 plantado em 16/12/2026 (acima).
- **A58 — ASVS por risco:** nível proporcional a demo estática sem
  dados pessoais: validação de entrada dos CSVs, codificação de saída
  (escape/neutralização de fórmula) e integridade do dataset são os
  controles centrais, todos com teste (`tests/test_validate.py`,
  `tests/test_fuzz.py`, `tests/test_dashboard.py`).
- **A59 — LLM/agente:** N/A por superfície inexistente — sem IA, modelo
  ou agente no produto; nenhum texto do dataset vira prompt.
- **A60 — KEV ∩ inventário:** inventário nomeado por artefato:
  runtime em `requirements.txt`/`pyproject.toml` (`duckdb==2.0.1`,
  `polars==2.2.0`, `pyarrow==26.0.1`); desenvolvimento em
  `requirements-dev.txt` (pytest, pip-audit e Jupyter pinados:
  `nbformat==5.10.4`, `nbconvert==7.16.6`, `ipykernel==6.29.5`,
  `jupyter_client==8.6.3`); actions em
  `.github/workflows/actions.lock` (SHA + owner/repo). Varredura:
  pip-audit (runtime+dev), Trivy fs CRITICAL/HIGH, Socket Firewall e
  Dependabot com cooldown no CI.
- **A61 — SLSA/proveniência:** sem release de artefato binário; SBOM
  CycloneDX gerado no job `sbom` do CI a partir de `requirements.txt`
  (`cyclonedx-py requirements requirements.txt -o sbom.json`, artefato
  `sbom`) e hashes SHA-256 dos CSVs brutos em
  `data/processed/metricas.json`. Limite nomeado: o SBOM cobre o
  runtime; dependências dev entram no pip-audit/Trivy, não no SBOM.
- **A62 — superfícies:** demo Pages, CSVs de entrada, notebook do
  leitor, dependências Python e actions (acima), cada uma com trava
  correspondente no CI (CSP/console, validação+fuzz, pins, SHA+lock).
- **A63 — humano:** demo e exportação levam a ressalva de conferir a
  cláusula do contrato; mês sem fonte nasce vazio e editável, nunca
  apresentado como oficial — o desenho protege quem negocia sob
  pressão de prazo.
- **A64 — resposta exercitada:** `INCIDENT-RESPONSE.md` com passos e
  trava de regressão obrigatória; dataset reproduzível permite
  republicar corrigido a partir dos CSVs versionados.

## Riscos residuais aceitos e registrados

- **Série parcial**: só dezembro/2026 oficial; os demais meses vazios
  e editáveis por desenho — limite de dado declarado, não exceção de
  segurança.
- **Headers no Pages**: compensação CSP via meta + frame-buster;
  findings de header do ZAP MEDIUM/LOW não falham o gate (HIGH falha).

## Auditoria adversarial (A54)

Reconhecimento da superfície, caça por categoria (auth N/A, dados,
injeção de CSV/fórmula, XSS na demo) e validação cética de cada achado.
Fuzzing cobre bytes aleatórios, NUL, UTF-8 inválido, colunas excedentes,
fórmulas e campo gigante.

## Canário A49

Canary token (web bug) A49 plantado em 16/12/2026 — tripwire de detecção: https://canarytokens.com/images/stuff/i6chtqpyjconull23kke2hvjr/post.jsp (URL nunca acessada pela manutenção; o workflow `canary-trava.yml` confere a presença nos dois arquivos e falha se ela sumir em silêncio).
