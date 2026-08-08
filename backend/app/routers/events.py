from __future__ import annotations

import csv
import io
import json
from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, Depends, File, Form, HTTPException, Query, UploadFile
from fastapi.responses import StreamingResponse
from PIL import Image, UnidentifiedImageError
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from ..config import settings
from ..db import get_db
from ..models import FireEvent
from ..schemas import DashboardStats, Detection, EventList, EventRead, EventStatusUpdate
from ..services.detector import annotate_image, get_detector


router = APIRouter(tags=["林火事件"])
ALLOWED_TYPES = {"image/jpeg": ".jpg", "image/png": ".png", "image/webp": ".webp"}


def serialize_event(event: FireEvent) -> EventRead:
    return EventRead.model_validate(event).model_copy(
        update={"detections": [Detection.model_validate(item) for item in json.loads(event.detections_json)]}
    )


@router.post("/analysis", response_model=EventRead, status_code=201)
async def analyze_image(
    image: UploadFile = File(...),
    latitude: float = Form(..., ge=-90, le=90),
    longitude: float = Form(..., ge=-180, le=180),
    location_name: str = Form("未命名监测点", min_length=1, max_length=120),
    db: Session = Depends(get_db),
):
    if image.content_type not in ALLOWED_TYPES:
        raise HTTPException(415, "仅支持 JPG、PNG 或 WebP 图片")
    content = await image.read(settings.max_upload_mb * 1024 * 1024 + 1)
    if len(content) > settings.max_upload_mb * 1024 * 1024:
        raise HTTPException(413, f"图片不能超过 {settings.max_upload_mb} MB")
    try:
        source = Image.open(io.BytesIO(content))
        source.load()
    except (UnidentifiedImageError, OSError) as exc:
        raise HTTPException(422, "图片内容无法解析") from exc

    settings.upload_dir.mkdir(parents=True, exist_ok=True)
    token = uuid4().hex
    source_name = f"{token}{ALLOWED_TYPES[image.content_type]}"
    annotated_name = f"{token}-annotated.jpg"
    source_path = settings.upload_dir / source_name
    annotated_path = settings.upload_dir / annotated_name
    source.convert("RGB").save(source_path, quality=92)

    detector = get_detector()
    result = detector.analyze(source)
    annotate_image(source, result).save(annotated_path, quality=92)
    fire_regions = sum(item.label == "fire" for item in result.detections)
    smoke_regions = sum(item.label == "smoke" for item in result.detections)
    event = FireEvent(
        location_name=location_name.strip(),
        latitude=latitude,
        longitude=longitude,
        risk_level=result.risk_level,
        confidence=result.confidence,
        detector=result.detector,
        fire_regions=fire_regions,
        smoke_regions=smoke_regions,
        image_url=f"/uploads/{source_name}",
        annotated_url=f"/uploads/{annotated_name}",
        detections_json=json.dumps([item.model_dump() for item in result.detections], ensure_ascii=False),
    )
    db.add(event)
    db.commit()
    db.refresh(event)
    return serialize_event(event)


@router.get("/events", response_model=EventList)
def list_events(
    status: str | None = Query(None),
    risk: str | None = Query(None),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
):
    query = select(FireEvent)
    count_query = select(func.count(FireEvent.id))
    if status:
        query = query.where(FireEvent.status == status)
        count_query = count_query.where(FireEvent.status == status)
    if risk:
        query = query.where(FireEvent.risk_level == risk)
        count_query = count_query.where(FireEvent.risk_level == risk)
    events = db.scalars(query.order_by(FireEvent.created_at.desc()).limit(limit)).all()
    total = db.scalar(count_query) or 0
    return EventList(items=[serialize_event(event) for event in events], total=total)


@router.patch("/events/{event_id}/status", response_model=EventRead)
def update_status(event_id: int, payload: EventStatusUpdate, db: Session = Depends(get_db)):
    event = db.get(FireEvent, event_id)
    if not event:
        raise HTTPException(404, "事件不存在")
    event.status = payload.status
    db.commit()
    db.refresh(event)
    return serialize_event(event)


@router.get("/stats", response_model=DashboardStats)
def dashboard_stats(db: Session = Depends(get_db)):
    return DashboardStats(
        total=db.scalar(select(func.count(FireEvent.id))) or 0,
        pending=db.scalar(select(func.count(FireEvent.id)).where(FireEvent.status == "待复核")) or 0,
        confirmed=db.scalar(select(func.count(FireEvent.id)).where(FireEvent.status == "已确认")) or 0,
        high_risk=db.scalar(select(func.count(FireEvent.id)).where(FireEvent.risk_level == "高")) or 0,
        latest_at=db.scalar(select(func.max(FireEvent.created_at))),
        detector_mode=get_detector().name,
    )


@router.get("/events.csv")
def export_events(db: Session = Depends(get_db)):
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["事件ID", "时间", "地点", "纬度", "经度", "风险", "状态", "置信度", "检测器"])
    for event in db.scalars(select(FireEvent).order_by(FireEvent.created_at.desc())):
        writer.writerow([
            event.id,
            event.created_at.isoformat(),
            event.location_name,
            event.latitude,
            event.longitude,
            event.risk_level,
            event.status,
            f"{event.confidence:.4f}",
            event.detector,
        ])
    content = "\ufeff" + output.getvalue()
    return StreamingResponse(
        iter([content.encode("utf-8")]),
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": "attachment; filename=forest-fire-events.csv"},
    )

