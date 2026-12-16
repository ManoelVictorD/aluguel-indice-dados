# Arquitetura

```
data/raw/*.csv ──► validate.py (oficial só com fonte+data; sem fonte = vazio editável)
                ──► finance.py (reajuste nos 3 índices, diferenças, projeção da cesta, exportação)
                ──► build.py (DuckDB + Polars cross-check)
                ──► data/processed/metricas.json + simulacoes.csv + aluguel.duckdb
                ──► docs/data.js (render_dashboard.py) ──► GitHub Pages
                ──► report/index.html (render_report.py, sem JS)
```

- Sem backend, sem coleta: a demo calcula e exporta no navegador.
- CSP `default-src 'none'`; dados gerados, nunca digitados na demo.
- CI reconstrói o dataset e exige igualdade com o `metricas.json`.
