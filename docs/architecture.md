Architecture Overview (GCP + OpenAI)

Data Flow
- Simulator → Pub/Sub topic `bus-events` (GPS/status events)
- Ingestion: Cloud Run (FastAPI) or Cloud Functions consume Pub/Sub, validate/enrich, write:
  - Hot store: Firestore (`bus-state`) for live dashboards/yard assignment
  - Cold/analytics: BigQuery (`fleet_analytics`) for KPIs/history

Yard Assignment & TSP Logic
- Event-driven Cloud Functions compute yard assignments and TSP requests.
- Optional Redis (MemoryStore) to cache latest bus states for low-latency reads.

Dashboards & APIs
- FastAPI on Cloud Run exposes APIs (NLQ, KPIs, assignments).
- Frontend (Next.js/React) on Cloud Run or Firebase Hosting with Google Maps JS API.
- Looker Studio connects to BigQuery for BI dashboards.

Reports & Slides
- Cloud Scheduler → Cloud Run/Functions job → BigQuery queries → Google Sheets/Slides API
- Outputs stored in Cloud Storage and shared via link.

Observability
- Cloud Logging / Monitoring / Error Reporting.

OpenAI (LLM)
- NL analytics (NL → SQL over approved BigQuery views)
- Anomaly summaries and incident triage
- TSP reasoning notes and executive narratives


