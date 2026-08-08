from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


BACKEND_DIR = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class Settings:
    app_name: str = "林火识别与态势研判系统"
    api_prefix: str = "/api/v1"
    database_url: str = os.getenv(
        "DATABASE_URL", f"sqlite:///{(BACKEND_DIR / 'data' / 'forest_fire.db').as_posix()}"
    )
    detector_mode: str = os.getenv("DETECTOR_MODE", "baseline").lower()
    yolo_model_path: str = os.getenv("YOLO_MODEL_PATH", "")
    max_upload_mb: int = int(os.getenv("MAX_UPLOAD_MB", "12"))
    upload_dir: Path = BACKEND_DIR / "data" / "uploads"


settings = Settings()

