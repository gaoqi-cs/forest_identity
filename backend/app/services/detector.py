from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Protocol

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from ..config import settings
from ..schemas import Detection


@dataclass
class AnalysisResult:
    detector: str
    detections: list[Detection]
    risk_level: str
    confidence: float


class Detector(Protocol):
    name: str

    def analyze(self, image: Image.Image) -> AnalysisResult: ...


class PixelBaselineDetector:
    """Transparent color-region baseline; useful for reproducible system validation."""

    name = "像素规则基线 v1"
    grid_size = 16

    def analyze(self, image: Image.Image) -> AnalysisResult:
        image = image.convert("RGB")
        scale = min(1.0, 960 / max(image.size))
        working = image.resize(
            (max(1, round(image.width * scale)), max(1, round(image.height * scale)))
        )
        rgb = np.asarray(working, dtype=np.float32)
        r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
        maximum = rgb.max(axis=2)
        minimum = rgb.min(axis=2)
        saturation = (maximum - minimum) / np.maximum(maximum, 1)

        fire_mask = (
            (r >= 145)
            & (r >= g * 1.10)
            & (g >= b * 1.08)
            & ((r - b) >= 45)
            & (saturation >= 0.28)
        )
        smoke_mask = (
            (maximum >= 85)
            & (maximum <= 220)
            & (saturation <= 0.16)
            & (np.indices(maximum.shape)[0] < maximum.shape[0] * 0.88)
        )

        detections = self._grid_regions(fire_mask, "fire", 0.035, scale, rgb)
        detections.extend(self._grid_regions(smoke_mask, "smoke", 0.58, scale, rgb))
        detections.sort(key=lambda item: item.confidence, reverse=True)

        confidence = detections[0].confidence if detections else 0.08
        fire_count = sum(item.label == "fire" for item in detections)
        smoke_count = sum(item.label == "smoke" for item in detections)
        risk = "高" if fire_count and confidence >= 0.72 else "中" if detections else "低"
        return AnalysisResult(self.name, detections[:12], risk, confidence)

    def _grid_regions(
        self,
        mask: np.ndarray,
        label: str,
        threshold: float,
        scale: float,
        rgb: np.ndarray,
    ) -> list[Detection]:
        height, width = mask.shape
        rows = cols = self.grid_size
        cell_h = max(1, int(np.ceil(height / rows)))
        cell_w = max(1, int(np.ceil(width / cols)))
        active = np.zeros((rows, cols), dtype=bool)
        ratios = np.zeros((rows, cols), dtype=np.float32)

        for row in range(rows):
            for col in range(cols):
                block = mask[row * cell_h : min((row + 1) * cell_h, height), col * cell_w : min((col + 1) * cell_w, width)]
                if block.size:
                    ratios[row, col] = float(block.mean())
                    active[row, col] = ratios[row, col] >= threshold

        regions: list[Detection] = []
        visited = np.zeros_like(active)
        for row in range(rows):
            for col in range(cols):
                if not active[row, col] or visited[row, col]:
                    continue
                stack = [(row, col)]
                visited[row, col] = True
                cells: list[tuple[int, int]] = []
                while stack:
                    current = stack.pop()
                    cells.append(current)
                    cr, cc = current
                    for nr, nc in ((cr - 1, cc), (cr + 1, cc), (cr, cc - 1), (cr, cc + 1)):
                        if 0 <= nr < rows and 0 <= nc < cols and active[nr, nc] and not visited[nr, nc]:
                            visited[nr, nc] = True
                            stack.append((nr, nc))

                min_row = min(item[0] for item in cells)
                max_row = max(item[0] for item in cells)
                min_col = min(item[1] for item in cells)
                max_col = max(item[1] for item in cells)
                x1, y1 = min_col * cell_w, min_row * cell_h
                x2, y2 = min((max_col + 1) * cell_w, width), min((max_row + 1) * cell_h, height)
                region_mask = mask[y1:y2, x1:x2]
                area_ratio = float(region_mask.sum() / mask.size)
                if area_ratio < 0.0015:
                    continue
                density = float(region_mask.mean())
                if label == "fire":
                    color_strength = float(np.clip((rgb[y1:y2, x1:x2, 0] - rgb[y1:y2, x1:x2, 2]).mean() / 160, 0, 1))
                    confidence = min(0.94, 0.34 + density * 0.42 + color_strength * 0.20 + min(area_ratio * 4, 0.12))
                else:
                    confidence = min(0.68, 0.24 + density * 0.35 + min(area_ratio * 2, 0.09))
                regions.append(
                    Detection(
                        label=label,
                        confidence=round(confidence, 4),
                        bbox=[round(x1 / scale), round(y1 / scale), round(x2 / scale), round(y2 / scale)],
                        area_ratio=round(area_ratio, 5),
                    )
                )
        return regions


class YoloDetector:
    name = "YOLO 自定义权重"

    def __init__(self, model_path: str):
        from ultralytics import YOLO

        self.model = YOLO(model_path)

    def analyze(self, image: Image.Image) -> AnalysisResult:
        result = self.model.predict(image, verbose=False)[0]
        detections: list[Detection] = []
        image_area = image.width * image.height
        for box in result.boxes:
            class_id = int(box.cls.item())
            label = str(result.names[class_id]).lower()
            if "fire" not in label and "smoke" not in label:
                continue
            x1, y1, x2, y2 = [round(value) for value in box.xyxy[0].tolist()]
            detections.append(
                Detection(
                    label="smoke" if "smoke" in label else "fire",
                    confidence=round(float(box.conf.item()), 4),
                    bbox=[x1, y1, x2, y2],
                    area_ratio=round(max(0, x2 - x1) * max(0, y2 - y1) / image_area, 5),
                )
            )
        detections.sort(key=lambda item: item.confidence, reverse=True)
        confidence = detections[0].confidence if detections else 0.0
        risk = "高" if any(d.label == "fire" for d in detections) and confidence >= 0.7 else "中" if detections else "低"
        return AnalysisResult(self.name, detections, risk, confidence)


def get_detector() -> Detector:
    if settings.detector_mode == "yolo" and settings.yolo_model_path:
        path = Path(settings.yolo_model_path)
        if not path.is_file():
            raise RuntimeError(f"YOLO_MODEL_PATH 不存在: {path}")
        return YoloDetector(str(path))
    return PixelBaselineDetector()


def annotate_image(image: Image.Image, result: AnalysisResult) -> Image.Image:
    annotated = image.convert("RGB").copy()
    draw = ImageDraw.Draw(annotated)
    font = ImageFont.load_default()
    colors = {"fire": "#dc3f24", "smoke": "#52616b"}
    for detection in result.detections:
        x1, y1, x2, y2 = detection.bbox
        color = colors[detection.label]
        draw.rectangle((x1, y1, x2, y2), outline=color, width=max(3, image.width // 320))
        label = f"{detection.label} {detection.confidence:.0%}"
        text_box = draw.textbbox((x1, y1), label, font=font)
        text_height = text_box[3] - text_box[1] + 6
        draw.rectangle((x1, max(0, y1 - text_height), x1 + text_box[2] - text_box[0] + 8, y1), fill=color)
        draw.text((x1 + 4, max(1, y1 - text_height + 3)), label, fill="white", font=font)
    return annotated

