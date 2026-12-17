import io
import json
from unittest.mock import patch

from app import create_app


def _client():
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()


def test_home_returns_200():
    res = _client().get("/")
    assert res.status_code == 200


def test_analyze_json_returns_200():
    fake_payload = json.dumps({
        "category": "Produtivo",
        "reply": "Chamado recebido.",
        "stats": {"time": "0.12s", "tokens": 40},
    })
    with patch("app.routes.main.classify_and_reply", return_value=fake_payload):
        res = _client().post("/analyze", json={"text": "Erro ao emitir boleto."})

    assert res.status_code == 200
    data = res.get_json()
    assert data["category"] == "Produtivo"
    assert data["stats"]["tokens"] == 40


def test_analyze_form_and_txt_upload():
    fake_payload = json.dumps({
        "category": "Improdutivo",
        "reply": "Agradecemos!",
        "stats": {"time": "0.10s", "tokens": 25},
    })
    with patch("app.routes.main.classify_and_reply", return_value=fake_payload):
        res_form = _client().post("/analyze", data={"text": "Obrigado pelo retorno."})
        assert res_form.status_code == 200

        res_file = _client().post(
            "/analyze",
            data={"file": (io.BytesIO(b"Conteudo do email"), "email.txt")},
            content_type="multipart/form-data",
        )
        assert res_file.status_code == 200


def test_analyze_empty_returns_400():
    res = _client().post("/analyze", json={"text": ""})
    assert res.status_code == 400
    assert "error" in res.get_json()
