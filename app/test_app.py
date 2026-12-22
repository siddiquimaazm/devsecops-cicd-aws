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
import runpy
from unittest.mock import patch

def test_main_block(monkeypatch):
    monkeypatch.setenv("APP_HOST", "127.0.0.1")
    monkeypatch.setenv("APP_PORT", "5000")
    monkeypatch.setenv("FLASK_DEBUG", "false")
    with patch("flask.Flask.run") as mock_run:
        runpy.run_path("app/app.py", run_name="__main__")
        mock_run.assert_called_once()
