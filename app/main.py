
from anthropic import APIError, RateLimitError
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.config import get_settings
from app.services.llm import (
    ClaudeService,
    LLMConfigurationError,
    LLMResponseError
)

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version="0.1.0"
)

class AskRequest(BaseModel):
    question: str = Field(
        min_length=3,
        max_length=2000
    )

class AskResponse(BaseModel):
    answer: str
    model: str
    input_tokens: int
    output_tokens: int
    stop_reason: str | None = None

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": settings.app_name
    }

@app.post("/ask", response_model=AskResponse)
def ask(request: AskRequest):

    try:
        return ClaudeService().generate(
            request.question
        )

    except LLMConfigurationError:
        raise HTTPException(
            status_code=503,
            detail="AI service is not configured."
        )

    except RateLimitError:
        raise HTTPException(
            status_code=429,
            detail="AI provider rate limit exceeded."
        )

    except (APIError, LLMResponseError):
        raise HTTPException(
            status_code=502,
            detail="AI provider request failed."
        )