from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class Detection(BaseModel):
    label: str
    confidence: float = Field(ge=0, le=1)
    bbox: list[int] = Field(min_length=4, max_length=4)
    area_ratio: float = Field(ge=0, le=1)


class EventRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    location_name: str
    latitude: float
    longitude: float
    risk_level: str
    status: str
    confidence: float
    detector: str
    fire_regions: int
    smoke_regions: int
    image_url: str
    annotated_url: str
    detections: list[Detection] = []


class EventList(BaseModel):
    items: list[EventRead]
    total: int


class EventStatusUpdate(BaseModel):
    status: str = Field(pattern="^(待复核|已确认|已排除)$")


class DashboardStats(BaseModel):
    total: int
    pending: int
    confirmed: int
    high_risk: int
    latest_at: datetime | None
    detector_mode: str

