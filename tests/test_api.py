
from unittest.mock import patch

from fastapi.testclient import TestClient

from app.main import app
from app.services.llm import LLMConfigurationError

client = TestClient(app)

def test_health():

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

@patch("app.main.ClaudeService.generate")
def test_ask_success(mock_generate):

    mock_generate.return_value = {
        "answer": "Three-way matching validates PO, GR and invoice.",
        "model": "test-model",
        "input_tokens": 20,
        "output_tokens": 30,
        "stop_reason": "end_turn"
    }

    response = client.post(
        "/ask",
        json={
            "question": "Explain three-way matching."
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "three-way matching" in data["answer"].lower()
    assert data["input_tokens"] == 20
    assert data["output_tokens"] == 30

    mock_generate.assert_called_once()

def test_invalid_question():

    response = client.post(
        "/ask",
        json={"question": ""}
    )

    assert response.status_code == 422

def test_oversized_question():

    response = client.post(
        "/ask",
        json={"question": "x" * 2001}
    )

    assert response.status_code == 422

@patch("app.main.ClaudeService.generate")
def test_missing_configuration(mock_generate):

    mock_generate.side_effect = LLMConfigurationError(
        "Missing configuration"
    )

    response = client.post(
        "/ask",
        json={"question": "Explain SAP FI."}
    )

    assert response.status_code == 503
    assert response.json()["detail"] == (
        "AI service is not configured."
    )