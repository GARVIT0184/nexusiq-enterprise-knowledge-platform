# NexusIQ Product Brief

**Status:** Draft — Day 1  
**Project type:** Portfolio / educational software project

## 1. Product vision

Help authorised users find trustworthy information inside a controlled collection of organisational documents, with clear references to the source material.

## 2. Problem statement

Employees and analysts may need to search across policies, manuals, reports, and technical documents. Basic file search can be insufficient when users phrase questions differently from the wording in a document. AI-generated answers can also be unreliable if they are not grounded in retrieved evidence.

NexusIQ will combine document processing, retrieval, and (in a later phase) grounded answer generation.

## 3. Initial target users

1. **Knowledge worker:** needs to locate relevant passages quickly.
2. **Operations or HR analyst:** searches approved policy and process documents.
3. **Technical team member:** searches manuals, runbooks, and engineering documentation.
4. **Workspace administrator:** manages the document collection and access permissions.

These are proposed personas for project design, not claims about validated customer demand.

## 4. Core user journey

1. An administrator creates or selects a workspace.
2. An authorised user uploads an allowed document.
3. The system validates and processes the document.
4. The user searches or asks a question.
5. The system returns relevant passages.
6. Each result identifies its source document and page/section when available.
7. The user can inspect the original source before relying on the result.

## 5. MVP boundaries

### In scope

- PDF and DOCX ingestion.
- File validation and extraction.
- Chunking with source metadata.
- Searchable document storage.
- Keyword and vector retrieval.
- Source-linked results.
- Basic automated tests and reproducible local setup.

### Out of scope for the first MVP

- Autonomous actions on behalf of users.
- Email or enterprise-drive integrations.
- Fine-tuning foundation models.
- Claims of legal, medical, or financial correctness.
- Production multi-region deployment.
- Uploading confidential or personally identifiable documents to third-party model providers.

## 6. Success measures to evaluate

The project will establish a small labelled question-and-passage dataset and measure:

- Retrieval Recall@K.
- Precision@K.
- Mean Reciprocal Rank (MRR).
- nDCG@K.
- Query latency.
- Parsing success rate.

Targets will be set only after a baseline has been measured.

## 7. Key risks

- Incorrect extraction from scanned or complex PDFs.
- Retrieval of irrelevant passages.
- Prompt injection embedded in documents.
- Cross-workspace data leakage.
- Sensitive content exposure through logs or model providers.
- High inference and embedding costs.

## 8. Open questions

- Which document types and size limits should the MVP support?
- Should OCR be included in the first release or deferred?
- Which embedding model provides the best quality/cost trade-off?
- Which LLM provider, if any, is appropriate for the demo?
- What is the minimum access-control model for the first working version?
