# Transient AI

> 🇧🇷 Resumo em português no [final deste arquivo](#resumo-em-português).

**Drafts of technical reports for electromagnetic transient studies.** The idea: you send the `.pl4`
file of an ATP simulation and a short description of the study, and get back a draft of the report.
A language model writes the prose, but never a number, a unit or a verdict: those are computed in
code and put in place of markers.

> The model writes the sentences, the code owns the numbers.

The result is always a draft, for an engineer to review and sign.

> 🚧 Work in progress — see the [roadmap](./ROADMAP.md).

## What works today

Only the skeleton of the API: `GET /health` and the settings, read from environment variables with
the prefix `TRANSIENT_AI_` or from a `.env` file (see [`.env.example`](./.env.example)). There is no
study, report or model yet.

```bash
uv sync
uv run uvicorn transient_ai.main:create_app --factory --reload
curl http://localhost:8000/health
```

## Development

Requirements: Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run pytest --cov
uv run ruff check . && uv run ruff format --check .
uv run mypy src tests
```

All studies in this repository are invented. None of them comes from a real study, company or
standard.

## License

[MIT](./LICENSE) © Nicolas Cardenas

---

## Resumo em português

**Transient AI** vai gerar rascunhos de relatórios de estudos de transitórios eletromagnéticos a
partir do arquivo `.pl4` do ATP e de uma descrição curta do estudo. O modelo de linguagem escreve as
frases, mas nunca um número, uma unidade ou um veredito: esses são calculados em código e entram no
lugar de marcadores. O resultado é sempre um rascunho, para um engenheiro revisar e assinar.

Projeto em desenvolvimento; o progresso está no [roadmap](./ROADMAP.md). Por enquanto só existem a
estrutura da API, com `GET /health`, e as configurações.
