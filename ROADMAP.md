# Roadmap

Each step is small, tested and committed on its own.

## Pure code

- [x] Project setup: uv, ruff, mypy (strict), pytest, CI, FastAPI with `/health`, settings
- [ ] Description of a study in JSON, strictly validated, with an invented example
- [ ] Facts, limits and verdicts, and numbers formatted in Portuguese and English
- [ ] Text with markers in place of the numbers: its validation, a mock writer and a fixed template
      for when the text of the model is refused

## The API

- [ ] Facts measured from a `.pl4` file with atp-pl4-toolkit, and a synthetic example file
- [ ] Studies: upload, list and delete, with SQLite, size limits and API keys
- [ ] Reports written in the background, with their attempts, and marked as interrupted if the
      server stops
- [ ] A real provider (OpenAI-compatible, which also serves local models), with timeouts and token
      counts

## The report

- [ ] Report model and HTML in one file, with figures; an example report compared in CI
- [ ] Evaluation: how many tampered drafts the validation catches, and how many right ones it
      refuses by mistake
- [ ] A page to upload a study, see its facts and read the report
- [ ] PDF, Docker, and a final README with screenshots and a Portuguese summary
