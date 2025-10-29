from typing import Iterable
import pandas as pd
from app.models.gps import GPSEvent


def compute_basic_kpis(events: Iterable[GPSEvent]) -> dict:
    df = pd.DataFrame([e.model_dump() for e in events])
    if df.empty:
        return {"vehicles": 0, "avg_speed_kph": 0.0}
    vehicles = df["vehicle_id"].nunique()
    avg_speed = float(df["speed_kph"].dropna().mean()) if "speed_kph" in df else 0.0
    return {"vehicles": int(vehicles), "avg_speed_kph": avg_speed}


