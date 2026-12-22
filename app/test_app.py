from pathlib import Path
import runpy
from unittest.mock import patch

from app import app


def test_home():
    client = app.test_client()
    res = client.get("/")
    assert res.status_code == 200
    assert res.get_json()["status"] == "running"


def test_health():
    client = app.test_client()
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json()["status"] == "healthy"


def test_main_block(monkeypatch):
    monkeypatch.setenv("APP_HOST", "127.0.0.1")
    monkeypatch.setenv("APP_PORT", "5000")
    monkeypatch.setenv("FLASK_DEBUG", "false")
    app_path = Path(__file__).resolve().parent / "app.py"
    with patch("flask.Flask.run") as mock_run:
        runpy.run_path(str(app_path), run_name="__main__")
        mock_run.assert_called_once()
