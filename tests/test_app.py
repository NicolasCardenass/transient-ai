from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from transient_ai import __version__
from transient_ai.config import Settings
from transient_ai.main import create_app


@pytest.fixture(autouse=True)
def no_local_settings(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """Keep a developer's own .env out of the tests: it is read from the current directory."""
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("TRANSIENT_AI_LOG_LEVEL", raising=False)


def test_health() -> None:
    response = TestClient(create_app(Settings())).get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "version": __version__}


def test_openapi_document() -> None:
    schema = TestClient(create_app()).get("/openapi.json").json()
    assert schema["info"] == {
        "title": "Transient AI",
        "version": __version__,
        "description": "Drafts of transient study reports, with every number computed in code.",
    }
    assert list(schema["paths"]) == ["/health"]


def test_settings_come_from_the_environment_and_from_a_file(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    assert Settings().log_level == "INFO"
    (tmp_path / ".env").write_text("TRANSIENT_AI_LOG_LEVEL=ERROR\nOTHER=1\n")
    assert Settings().log_level == "ERROR"
    monkeypatch.setenv("TRANSIENT_AI_LOG_LEVEL", "DEBUG")
    assert Settings().log_level == "DEBUG"


def test_settings_reject_invalid_values(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("TRANSIENT_AI_LOG_LEVEL", "LOUD")
    with pytest.raises(ValidationError, match="log_level"):
        create_app()
