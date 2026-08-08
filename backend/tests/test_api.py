from io import BytesIO

from fastapi.testclient import TestClient
from PIL import Image, ImageDraw

from app.main import app


def make_test_image() -> bytes:
    image = Image.new("RGB", (320, 220), "#27352f")
    draw = ImageDraw.Draw(image)
    draw.ellipse((105, 55, 220, 205), fill="#f05a24")
    draw.ellipse((135, 80, 195, 190), fill="#ffd34d")
    output = BytesIO()
    image.save(output, format="JPEG", quality=95)
    return output.getvalue()


def test_health_and_pixel_analysis():
    with TestClient(app) as client:
        assert client.get("/health").json()["status"] == "ok"
        response = client.post(
            "/api/v1/analysis",
            data={"latitude": "26.0745", "longitude": "119.2965", "location_name": "测试林区"},
            files={"image": ("fire.jpg", make_test_image(), "image/jpeg")},
        )
        assert response.status_code == 201, response.text
        payload = response.json()
        assert payload["fire_regions"] >= 1
        assert payload["confidence"] > 0.5
        assert payload["detections"][0]["bbox"] != [0, 0, 0, 0]


def test_rejects_non_image_upload():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/analysis",
            data={"latitude": "26", "longitude": "119", "location_name": "测试林区"},
            files={"image": ("note.txt", b"not an image", "text/plain")},
        )
        assert response.status_code == 415

