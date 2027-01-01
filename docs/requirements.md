# NexusIQ Requirements

**Status:** Draft — Day 1

## Functional requirements

| ID | Requirement | Priority | Acceptance evidence |
|---|---|---:|---|
| FR-01 | An authorised user can upload a PDF or DOCX file. | Must | Valid sample files are accepted; unsupported files are rejected. |
| FR-02 | The system validates file type and configured size limits. | Must | Tests cover invalid extension, MIME mismatch, and oversized input. |
| FR-03 | The system extracts text from supported documents. | Must | Extracted text is checked against known sample content. |
| FR-04 | Extracted chunks retain document and page/section metadata where available. | Must | Retrieval result links to its source metadata. |
| FR-05 | Users can run keyword search over indexed content. | Must | Search returns matching passages for a test corpus. |
| FR-06 | Users can run semantic search over indexed content. | Must | A paraphrased query retrieves a relevant labelled passage. |
| FR-07 | The system can combine keyword and semantic results. | Should | Hybrid retrieval is compared with each baseline. |
| FR-08 | Results display source references. | Must | Each result includes a document identifier and available page reference. |
| FR-09 | Users can delete a document and its indexed chunks. | Should | A deleted document is no longer retrievable. |
| FR-10 | The system can generate an answer grounded in retrieved passages. | Later | Answer includes verifiable citations to retrieved sources. |

## Non-functional requirements

| ID | Requirement | Initial design consideration |
|---|---|---|
| NFR-01 | Security | Validate uploads; never execute uploaded content. |
| NFR-02 | Access control | Enforce workspace/document permissions in retrieval queries. |
| NFR-03 | Reliability | Return explicit processing states and useful errors. |
| NFR-04 | Maintainability | Keep ingestion, retrieval, generation, and API layers modular. |
| NFR-05 | Testability | Unit-test parsers and services; integration-test database flows. |
| NFR-06 | Observability | Record structured operational events without logging document secrets. |
| NFR-07 | Reproducibility | Provide documented setup and Docker-based local dependencies. |
| NFR-08 | Performance | Measure ingestion and query latency on a documented test corpus. |
| NFR-09 | Privacy | Use public or synthetic documents for the public demo. |
| NFR-10 | Portability | Keep model-provider integration behind replaceable interfaces. |

## Acceptance policy

A requirement is complete only when its acceptance evidence exists. Do not mark an item complete merely because code has been generated.
