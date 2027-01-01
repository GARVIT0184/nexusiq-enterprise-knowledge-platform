# ADR-001: Start with a Modular Monolith

- **Status:** Accepted for MVP; revisit if evidence requires a change.
- **Date:** 2027-01-01

## Context

NexusIQ needs document ingestion, parsing, chunking, embeddings, retrieval, and API functionality. The project is being developed by an individual with a one-hour daily time budget. Starting with distributed services would add deployment and operational complexity before the system has validated requirements.

## Decision

Build one FastAPI application with clearly separated modules:

- `api`: HTTP routes and request/response handling.
- `core`: configuration, security, logging.
- `models`: persistence models.
- `repositories`: database access.
- `services/ingestion`: file validation and parsing.
- `services/chunking`: chunk creation and metadata.
- `services/embeddings`: embedding provider interface and implementations.
- `services/retrieval`: keyword, vector, and hybrid retrieval.
- `services/generation`: later LLM integration.
- `services/evaluation`: retrieval and answer evaluation.
- `workers`: background processing, introduced when required.

PostgreSQL is the initial system of record. pgvector is the candidate vector-search extension.

## Consequences

### Positive

- Lower local-development and deployment complexity.
- Easier end-to-end testing.
- Clear module boundaries without network overhead.
- Easier to understand and explain in interviews.

### Trade-offs

- The application is deployed as one unit initially.
- Long-running ingestion may need a separate worker process.
- Module boundaries must be maintained to avoid a tightly coupled codebase.

## Revisit when

- Ingestion workload requires independent scaling.
- Retrieval and API workloads have materially different scaling needs.
- Operational measurements demonstrate a bottleneck that modular separation cannot solve.
