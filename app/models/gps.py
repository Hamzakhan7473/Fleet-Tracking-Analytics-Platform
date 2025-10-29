from pydantic import BaseModel, Field


class GPSEvent(BaseModel):
    vehicle_id: str = Field(..., description="Unique vehicle identifier")
    timestamp_ms: int = Field(..., description="Event timestamp in milliseconds")
    latitude: float
    longitude: float
    speed_kph: float | None = None
    heading_deg: float | None = None
    route_id: str | None = None
    trip_id: str | None = None


