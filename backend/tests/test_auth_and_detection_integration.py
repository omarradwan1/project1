import pytest

from app.api.routes import detection
from app.services import upload_validation


@pytest.mark.asyncio
async def test_refresh_token_reuse_forces_session_invalidation(client):
    signup_payload = {
        "email": "farmer@example.com",
        "full_name": "Farm User",
        "password": "supersecure123",
    }
    signup_response = await client.post("/api/auth/signup", json=signup_payload)
    assert signup_response.status_code == 200

    login_response = await client.post(
        "/api/auth/login",
        json={"email": signup_payload["email"], "password": signup_payload["password"]},
    )
    assert login_response.status_code == 200
    tokens_1 = login_response.json()

    refresh_response = await client.post("/api/auth/refresh", json={"refresh_token": tokens_1["refresh_token"]})
    assert refresh_response.status_code == 200
    tokens_2 = refresh_response.json()

    reused_response = await client.post("/api/auth/refresh", json={"refresh_token": tokens_1["refresh_token"]})
    assert reused_response.status_code == 401
    assert reused_response.json()["detail"] == "Refresh token reuse detected"

    invalidated_response = await client.post("/api/auth/refresh", json={"refresh_token": tokens_2["refresh_token"]})
    assert invalidated_response.status_code == 401


@pytest.mark.asyncio
async def test_logout_revokes_current_refresh_token(client):
    signup_payload = {
        "email": "logout@example.com",
        "full_name": "Logout User",
        "password": "supersecure123",
    }
    await client.post("/api/auth/signup", json=signup_payload)

    login_response = await client.post(
        "/api/auth/login",
        json={"email": signup_payload["email"], "password": signup_payload["password"]},
    )
    tokens = login_response.json()

    logout_response = await client.post("/api/auth/logout", json={"refresh_token": tokens["refresh_token"]})
    assert logout_response.status_code == 200

    refresh_response = await client.post("/api/auth/refresh", json={"refresh_token": tokens["refresh_token"]})
    assert refresh_response.status_code == 401


@pytest.mark.asyncio
async def test_detect_rejects_invalid_mime_type(client):
    signup_payload = {
        "email": "detect-mime@example.com",
        "full_name": "Detect User",
        "password": "supersecure123",
    }
    await client.post("/api/auth/signup", json=signup_payload)
    login_response = await client.post(
        "/api/auth/login",
        json={"email": signup_payload["email"], "password": signup_payload["password"]},
    )
    access_token = login_response.json()["access_token"]

    response = await client.post(
        "/api/detect",
        headers={"Authorization": f"Bearer {access_token}"},
        data={"domain": "color"},
        files={"image": ("leaf.txt", b"this-is-not-an-image", "text/plain")},
    )

    assert response.status_code == 415


@pytest.mark.asyncio
async def test_detect_rejects_oversized_image(client, monkeypatch):
    monkeypatch.setattr(upload_validation.settings, "upload_max_bytes", 128)

    signup_payload = {
        "email": "detect-size@example.com",
        "full_name": "Detect Size User",
        "password": "supersecure123",
    }
    await client.post("/api/auth/signup", json=signup_payload)
    login_response = await client.post(
        "/api/auth/login",
        json={"email": signup_payload["email"], "password": signup_payload["password"]},
    )
    access_token = login_response.json()["access_token"]

    oversized_bytes = b"\x89PNG" + (b"a" * 1024)
    response = await client.post(
        "/api/detect",
        headers={"Authorization": f"Bearer {access_token}"},
        data={"domain": "color"},
        files={"image": ("leaf.png", oversized_bytes, "image/png")},
    )

    assert response.status_code == 413


@pytest.mark.asyncio
async def test_detect_returns_disease_name(client):
    signup_payload = {
        "email": "detect-disease-name@example.com",
        "full_name": "Detect Disease User",
        "password": "supersecure123",
    }
    await client.post("/api/auth/signup", json=signup_payload)
    login_response = await client.post(
        "/api/auth/login",
        json={"email": signup_payload["email"], "password": signup_payload["password"]},
    )
    access_token = login_response.json()["access_token"]

    response = await client.post(
        "/api/detect",
        headers={"Authorization": f"Bearer {access_token}"},
        data={"domain": "color"},
        files={"image": ("leaf.png", _png_bytes(), "image/png")},
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["disease"] == "healthy"
    assert payload["disease_name"] == "healthy"


@pytest.mark.asyncio
async def test_detect_rejects_non_plant_with_clear_message(client, monkeypatch):
    class NonPlantAIService:
        def predict(self, image_bytes):
            return {
                "index": 0,
                "label": "Tomato___healthy",
                "confidence": 0.91,
                "is_plant": False,
                "plant_score": 0.02,
            }

    monkeypatch.setattr(detection.router, "ai_service", NonPlantAIService())

    signup_payload = {
        "email": "detect-non-plant@example.com",
        "full_name": "Detect Non Plant User",
        "password": "supersecure123",
    }
    await client.post("/api/auth/signup", json=signup_payload)
    login_response = await client.post(
        "/api/auth/login",
        json={"email": signup_payload["email"], "password": signup_payload["password"]},
    )
    access_token = login_response.json()["access_token"]

    response = await client.post(
        "/api/detect",
        headers={"Authorization": f"Bearer {access_token}"},
        data={"domain": "color"},
        files={"image": ("not-plant.png", _png_bytes(), "image/png")},
    )

    assert response.status_code == 422
    assert response.json()["detail"] == "الصورة مش نبات. ارفع صورة واضحة لورقة نبات."


def _png_bytes() -> bytes:
    from io import BytesIO

    from PIL import Image

    image = Image.new("RGB", (64, 64), (80, 140, 70))
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    return buffer.getvalue()
