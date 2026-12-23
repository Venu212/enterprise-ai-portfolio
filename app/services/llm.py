
from anthropic import Anthropic

from app.config import get_settings

class LLMConfigurationError(Exception):
    pass

class LLMResponseError(Exception):
    pass

class ClaudeService:

    def generate(self, question: str) -> dict:

        settings = get_settings()

        if (
            not settings.anthropic_api_key
            or not settings.anthropic_api_key.get_secret_value()
            or not settings.claude_model.strip()
        ):
            raise LLMConfigurationError(
                "Claude configuration is incomplete."
            )

        with Anthropic(
            api_key=(
                settings.anthropic_api_key
                .get_secret_value()
            ),
            timeout=30.0,
            max_retries=1
        ) as client:

            response = client.messages.create(
                model=settings.claude_model,
                max_tokens=settings.claude_max_tokens,
                system=(
                    "You are an enterprise knowledge assistant. "
                    "Provide concise and accurate answers. "
                    "Do not invent company-specific policies. "
                    "Clearly identify assumptions and uncertainty."
                ),
                messages=[
                    {
                        "role": "user",
                        "content": question
                    }
                ]
            )

        answer = "\n".join(
            block.text
            for block in response.content
            if block.type == "text"
        )

        if not answer.strip():
            raise LLMResponseError(
                "No text response received."
            )

        return {
            "answer": answer,
            "model": response.model,
            "input_tokens": response.usage.input_tokens,
            "output_tokens": response.usage.output_tokens,
            "stop_reason": response.stop_reason
        }