# Enterprise Knowledge Intelligence

A production-oriented enterprise AI knowledge
platform using Claude, FastAPI, LangGraph,
PostgreSQL, pgvector and MCP.

## Current Milestone

Day 1: FastAPI foundation and Claude integration.

## Implemented

- Health endpoint
- Typed AI request and response contracts
- Claude service integration
- Environment-based configuration
- Mocked automated API tests
- Token usage reporting

## Local Setup

1. Create a Python virtual environment.
2. Install requirements.txt.
3. Copy .env.example to .env.
4. Configure Claude API credentials and model.
5. Start the application.

## Run

python -m uvicorn app.main:app --reload

## Test

python -m pytest -v

## Security

Development use only.
Do not expose publicly.
Never commit credentials or employer data.

## Architecture Decisions

See docs/adr/.