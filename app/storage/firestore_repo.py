import os
from typing import Any, Dict

try:
    from google.cloud import firestore  # type: ignore
except Exception:  # pragma: no cover
    firestore = None  # type: ignore


class FirestoreRepository:
    def __init__(self, collection: str | None = None) -> None:
        self.collection = collection or os.getenv("FIRESTORE_COLLECTION", "bus-state")
        self._client = firestore.Client() if firestore else None

    def upsert_bus_state(self, vehicle_id: str, state: Dict[str, Any]) -> None:
        if not self._client:  # local without GCP
            return
        doc_ref = self._client.collection(self.collection).document(vehicle_id)
        doc_ref.set(state, merge=True)


