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
| A06 Vulnerable Components | Dependências/actions | pip-audit, Dependabot com cooldown, Socket, SBOM, SHA pins + actions.lock, Scorecard |
| A07 Auth Failures | N/A | Sem autenticação |
| A08 Software/Data Integrity | Build adulterado | CI reconstrói e compara `metricas.json`; hashes SHA-256 dos CSVs brutos |
| A49 canary | Criação tentada em 16/12/2026 (uma tentativa); rota não retornou token | Ressalva registrada; `canary-trava.yml` instalado e falhando até o plantio da URL https aqui e no README; nunca acessar a URL |
| A10 SSRF | N/A | Nenhuma requisição a partir de entrada do usuário |

## Cobertura A57–A64

- A57 catálogo: superfícies acima mapeadas; gap nomeado = canário A49
  pendente de plantio (ressalva), sem cobertura absoluta declarada.
- A58 ASVS: nível proporcional a demo estática sem dados pessoais.
- A59 LLM/agente: N/A — sem IA no produto.
- A60 KEV∩inventário: dependências mínimas e auditadas no CI.
- A61 SLSA: sem release de artefato; SBOM publicado no CI.
- A62 superfícies: demo, CSVs, dependências, actions (acima).
- A63 humano: exportação e demo levam a ressalva de conferir a
  cláusula do contrato.
- A64 resposta exercitada: `INCIDENT-RESPONSE.md` com passos e trava
  de regressão obrigatória.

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
