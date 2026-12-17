import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import app  # noqa: E402


def test_responde_200_con_json():
    r = app.handler({}, None)
    assert r["statusCode"] == 200
    assert r["headers"]["Content-Type"].startswith("application/json")


def test_incluye_version_del_despliegue(monkeypatch):
    monkeypatch.setenv("VERSION", "abc123")
    cuerpo = json.loads(app.handler({}, None)["body"])
    assert cuerpo["version"] == "abc123"
    assert {"mensaje", "region", "hora_utc"} <= cuerpo.keys()
