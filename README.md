# YTX App

YTX API is a FastAPI-powered backend paired with a Vue-based UI for extracting insights from YouTube videos. Users submit a YouTube URL alongside optional processing instructions, and the system orchestrates data collection, analysis, and delivery of structured results.

## Project Vision

- Provide a simple UX for submitting a YouTube link and choosing processing options (e.g., transcript extraction, summarisation preferences, language, output format).
- Convert the request into asynchronous jobs handled by the FastAPI backend.
- Store results in a queryable format so users can review, export, or share the processed data.

## Architecture Overview

- **Frontend**: Vue 3 + Vite SPA served behind the API origin or via static hosting. Communicates with the backend through a JSON API.
- **Backend**: FastAPI application exposing REST endpoints for submission, status polling, and result retrieval. Uses Pydantic models for validation and SQLAlchemy for persistence.
- **Processing Layer**: FastAPI BackgroundTasks for MVP; migrate to background worker (Celery or RQ) that executes download/parsing tasks, invokes third-party libraries (e.g., `yt-dlp`, `whisper`, `langchain`), and stores outputs.
- **Storage**: SQLite for MVP development; migrate to PostgreSQL for production. Object storage (S3-compatible) for larger artefacts if needed.
- **Auth**: Start with API-key or token-based auth; revisit OAuth or JWT once multi-user support is required.

## Key User Flows

1. User submits a URL with requested options.
2. Backend validates the payload, persists a job record, and enqueues processing work.
3. Worker downloads video assets/transcripts, runs configured analyzers, and writes results.
4. Frontend polls for job status, then renders the final report or offers downloads.

## Feature Roadmap

- **MVP** (Current Implementation)
  - ✅ Endpoint to submit a YouTube URL plus minimal options.
  - ✅ SQLite database with job tracking and status management.
  - ✅ Background job that downloads videos using yt-dlp.
  - 🚧 Simple Vue form that shows submission state and displays results on completion.
  - 🚧 Transcript extraction (Whisper integration) and text processing.
- **Phase 2**
  - Summaries, timestamps, and keyword extraction.
  - Downloadable formatted outputs (Markdown, JSON).
  - Basic history view of past submissions.
- **Phase 3**
  - User accounts, authentication, team sharing.
  - Advanced analytics (sentiment, topic modelling) powered by LLM integrations.
  - Webhooks or email notifications when jobs complete.

## Technical Task Breakdown

- **Project Scaffolding**
  - Initialise FastAPI project with Poetry/uv or pip-tools for dependency management.
  - Create Vue 3 project (Vite) with TypeScript strict mode.
  - Configure Docker Compose for local dev spanning API, worker, and Postgres.
- **Backend Development**
  - ✅ Define Pydantic models and FastAPI routers for job submission and status retrieval.
  - ✅ SQLite database setup with SQLAlchemy models for job tracking.
  - ✅ FastAPI BackgroundTasks for video processing (MVP implementation).
  - ✅ Basic processing pipeline using `yt-dlp` for video downloads.
  - 🚧 Integrate `openai-whisper` or `faster-whisper` for transcript extraction.
  - 🔮 Future: Migrate to Celery/RQ with Redis for job queueing in production.
- **Frontend Development**
  - Build form for URL submission with client-side validation.
  - Implement status polling with composables and state management (Pinia).
  - Create result views with syntax highlighting and export buttons.
- **Observability & Ops**
  - Add logging configuration, request tracing, and structured logs.
  - Plan for metrics (Prometheus) and health checks.
  - Set up basic CI (lint, test) and formatting hooks (pre-commit).

## Testing Strategy

- Backend: pytest with async support, fixtures for job queue and database. Use factory data and mock external network calls.
- Frontend: Vitest + Testing Library for components; Playwright/Cypress for end-to-end flows once MVP stabilises.
- Worker: integration tests around the processing pipeline using sample YouTube URLs (cached assets to avoid live downloads).

## Development Environment

- Python 3.11+
- Node.js 20+
- SQLite (included with Python) for local development; Redis and PostgreSQL for production via Docker Compose.
- Recommended tooling: `pip` for Python deps (or `poetry`/`uv`), `pnpm` for frontend, `ruff` + `black` + `isort` for lint/format.

## Deployment Considerations

- Containerise API, worker, and frontend assets. Use a single `docker-compose.yml` for dev and a production-ready `docker-compose.prod.yml` template.
- Prefer managed Postgres/Redis services in production.
- Configure object storage (S3, GCS) once large artefacts are introduced.
- Implement rate limits and request validation to protect against abuse.

## Open Questions

- Which transcript generation strategy should be default (YouTube captions vs. Whisper inference)?
- Are there budget constraints for LLM or speech-to-text APIs?
- What retention period and storage limits are acceptable for processed artefacts?
- Do we need multi-tenant support from day one, or can we defer until user accounts are required?

## Next Steps

1. Confirm functional scope of the MVP (transcript only vs. summary/extras).
2. Decide on queueing stack (Celery vs. RQ) and transcript tooling.
3. Set up repository scaffolding, base Docker Compose, and CI skeleton.
4. Implement MVP submission endpoint + mocked worker to validate end-to-end flow.
