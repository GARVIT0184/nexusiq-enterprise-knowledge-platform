# NexusIQ — Enterprise Knowledge Intelligence Platform

NexusIQ is a portfolio project exploring how organisations can search and retrieve information from internal documents with reliable source attribution.

## Day 1 status

This repository currently contains the initial product brief, requirements draft, architecture decision record, and research templates. It is a planning baseline, not a functioning RAG application yet.

## Problem

Organisations store policies, reports, manuals, and technical documentation across many files. Finding the right passage can be slow, and answers without traceable sources are difficult to trust.

NexusIQ aims to let an authorised user search an approved document collection and receive relevant passages with document and page references.

## Initial scope

- Ingest PDF and DOCX documents.
- Extract text while preserving source metadata where available.
- Search document content using keyword and semantic retrieval.
- Present retrieved passages with source references.
- Later: generate grounded answers with citations and evaluate retrieval quality.

## Proposed stack

- Backend: Python and FastAPI
- Frontend: React and TypeScript
- Database: PostgreSQL with pgvector
- Embeddings: Sentence Transformers (initial candidate; benchmark before final selection)
- Infrastructure: Docker and GitHub Actions

## Documentation

- [Product brief](docs/product-brief.md)
- [Requirements](docs/requirements.md)
- [Architecture decision: modular monolith](docs/architecture/ADR-001-modular-monolith.md)
- [Competitor research template](docs/research/competitor-review-template.md)
- [Day 1 development log](docs/development-log/2027-01-01.md)

## Current limitations and open decisions

- No application code has been implemented yet.
- Model/provider choice must be validated against cost, latency, privacy, and quality.
- Authentication and tenant-isolation design need a threat-model review before handling real customer documents.
- Only public or synthetic documents should be used in the portfolio demo.

## Development principle

Every feature must be runnable, tested, and explainable. Do not claim performance, accuracy, or security properties until they have been measured.
