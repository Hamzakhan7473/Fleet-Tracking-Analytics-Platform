# Fleet Tracking & Analytics Platform (GCP + OpenAI)

Jan 2025 – Mar 2025 | Individual Project

A cloud-native fleet tracking and analytics platform on Google Cloud Platform with OpenAI-powered natural language analytics. Features real-time GPS ingestion, yard assignment dashboards, transit signal priority logic, and automated reporting.

## About

Cloud-native platform to ingest real-time bus GPS, analyze fleet performance, and visualize yard status with natural-language analytics powered by OpenAI.

## Features

- **Real-time GPS ingestion**: Pub/Sub → Cloud Run/Functions → Firestore (hot) + BigQuery (cold)
- **Yard Assignment Dashboard**: Visualize idle/active/delayed vehicles (inspired by Bus Trek/Yard Trek)
- **Natural Language Analytics**: Operators ask questions; OpenAI converts NL→SQL over approved BigQuery views
- **Analytics**: Signal priority requests, route delays, depot utilization using Python (Pandas, Plotly)
- **Automated Reporting**: Daily reports to Google Sheets/Slides, stored in Cloud Storage
- **FastAPI services**: Dockerized, CI/CD via GitHub Actions

## Architecture

- **Data Flow**: Simulator → Pub/Sub topic `bus-events` → Cloud Run/Functions validate & enrich → Firestore (live state) + BigQuery (analytics)
- **Services**: Cloud Run (FastAPI APIs), Cloud Functions (yard assignment, TSP logic)
- **Storage**: Firestore (real-time dashboard), BigQuery (KPIs, history), Cloud Storage (artifacts)
- **AI**: OpenAI for NL→SQL translation, anomaly summaries, executive report narratives
- **Observability**: Cloud Logging, Monitoring, Error Reporting

See [docs/architecture.md](docs/architecture.md) for detailed architecture.

## Getting Started

### Docker (Recommended)
```bash
docker compose up --build
```

### Local Development
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp env.example .env  # Add your GCP/OpenAI credentials
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

API will be available at `http://localhost:8000`
- Health: `GET /health`
- NLQ: `POST /api/nlq/query` with `{"question": "..."}`

## Project Structure

- `app/` - FastAPI service, routers, services
  - `api/` - API endpoints (health, NLQ)
  - `gcp/` - Pub/Sub utilities
  - `storage/` - Firestore & BigQuery repositories
  - `llm/` - OpenAI client for NL→SQL
  - `analytics/` - KPI computation
  - `reporting/` - Daily report generation
- `docs/` - Architecture and runbooks
- `tests/` - Unit tests
- `scripts/` - Helper scripts
- `.github/workflows/` - CI/CD pipelines

## Tech Stack

**GCP**: Pub/Sub, Cloud Run, Cloud Functions, Firestore, BigQuery, Cloud Storage, Looker Studio, Google Maps JS API  
**AI**: OpenAI (GPT-4o-mini)  
**Backend**: Python, FastAPI, Pandas, Plotly  
**DevOps**: Docker, GitHub Actions

## Documentation

-多地 [Architecture](docs/architecture.md) - System architecture and data flow
- [Operations Runbook](docs/runbooks/operations.md) - Operational procedures

## License

MIT
