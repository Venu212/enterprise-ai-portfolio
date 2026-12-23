# ADR-001: Modular Monolith Architecture

## Status
Accepted for initial implementation.

## Context
The project requires an enterprise knowledge
assistant with API, retrieval, orchestration,
security and evaluation capabilities.

## Decision
Use Python and FastAPI with modular service
boundaries. Start with local development.

## Alternatives
- Microservices
- Serverless functions
- Direct LLM SDK scripts

## Consequences
- Reduced initial operational complexity.
- Easier testing and local development.
- Service boundaries permit future extraction.
- Independent scaling may require refactoring.

## Security
Secrets remain outside source control.
The initial API is restricted to localhost.
Only synthetic or public data is permitted.