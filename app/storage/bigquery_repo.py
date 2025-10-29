import os
from typing import Any

try:
    from google.cloud import bigquery  # type: ignore
except Exception:  # pragma: no cover
    bigquery = None  # type: ignore


class BigQueryRepository:
    def __init__(self, dataset: str | None = None) -> None:
        self.dataset = dataset or os.getenv("BIGQUERY_DATASET", "fleet_analytics")
        self._client = bigquery.Client() if bigquery else None

    def run_query(self, sql: str) -> list[dict[str, Any]]:
        if not self._client:
            return []
        job = self._client.query(sql)
        rows = [dict(row) for row in job.result()]
        return rows


