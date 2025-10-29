from typing import Iterable
import time

from app.models.gps import GPSEvent


def simulate_gps_stream(events: Iterable[GPSEvent]) -> None:
    for event in events:
        _ = event
        time.sleep(0.001)


