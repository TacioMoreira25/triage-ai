import json
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

from app.services.ai_service import classify_and_reply


def _mock_completion(content: str, total_tokens: int = 42):
    return SimpleNamespace(
        choices=[SimpleNamespace(message=SimpleNamespace(content=content))],
        usage=SimpleNamespace(total_tokens=total_tokens),
    )


def test_classify_and_reply_pure_json():
    mock_client = MagicMock()
    mock_client.chat.completions.create.return_value = _mock_completion(
        '{"category": "Produtivo", "reply": "Vamos verificar seu chamado."}', 55
    )

    with patch("app.services.ai_service.get_client", return_value=mock_client):
        result = json.loads(classify_and_reply("Preciso de suporte na fatura."))

    assert result["category"] == "Produtivo"
    assert result["reply"] == "Vamos verificar seu chamado."
    assert result["stats"]["tokens"] == 55
    assert result["stats"]["time"].endswith("s")


def test_classify_and_reply_markdown_wrapped_json():
    mock_client = MagicMock()
    mock_client.chat.completions.create.return_value = _mock_completion(
        '```json\n{"category": "Improdutivo", "reply": "Obrigado pelo contato!"}\n```',
        30,
    )

    with patch("app.services.ai_service.get_client", return_value=mock_client):
        result = json.loads(classify_and_reply("Feliz natal a toda equipe!"))

    assert result["category"] == "Improdutivo"
    assert result["reply"] == "Obrigado pelo contato!"
    assert result["stats"]["tokens"] == 30


def test_classify_and_reply_rate_limit_429():
    mock_client = MagicMock()
    mock_client.chat.completions.create.side_effect = Exception("Error code: 429 rate limit")

    with patch("app.services.ai_service.get_client", return_value=mock_client):
        result = json.loads(classify_and_reply("Teste de limite"))

    assert result["category"] == "Erro Interno"
    assert "30 requisições por minuto" in result["reply"]
    assert result["stats"] == {"time": "0s", "tokens": 0}


def test_classify_and_reply_generic_error():
    mock_client = MagicMock()
    mock_client.chat.completions.create.side_effect = RuntimeError("Connection timeout")

    with patch("app.services.ai_service.get_client", return_value=mock_client):
        result = json.loads(classify_and_reply("Teste de erro"))

    assert result["category"] == "Erro Interno"
    assert result["stats"] == {"time": "0s", "tokens": 0}
