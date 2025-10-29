import base64
import json
from typing import Any, Dict

from app.models.gps import GPSEvent


def decode_pubsub_message(message: Dict[str, Any]) -> GPSEvent:
    data_b64 = message.get("data", "")
    decoded = base64.b64decode(data_b64).decode("utf-8")
    payload = json.loads(decoded)
    return GPSEvent(**payload)


