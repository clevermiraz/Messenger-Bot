import hashlib
import hmac

from fastapi import APIRouter, HTTPException, Request

from .config import settings
from .handlers import process_messaging_event

router = APIRouter()


@router.get("/webhook")
async def verify_webhook(hub_mode: str = None, hub_verify_token: str = None, hub_challenge: str = None):
    if hub_mode == "subscribe" and hub_verify_token == settings.FB_VERIFY_TOKEN:
        return int(hub_challenge)
    raise HTTPException(status_code=403, detail="Verification failed.")


def verify_signature(app_secret: str, payload: bytes, signature_header: str) -> bool:
    if not signature_header:
        return False
    # header expected: sha256=...
    try:
        sig_prefix, sig_hash = signature_header.split("=", 1)
    except Exception:
        return False
    if sig_prefix != "sha256":
        return False
    mac = hmac.new(app_secret.encode(), msg=payload, digestmod=hashlib.sha256)
    expected = mac.hexdigest()
    return hmac.compare_digest(expected, sig_hash)


@router.post("/webhook")
async def fb_post(request: Request):
    body = await request.body()
    signature = request.headers.get("X-Hub-Signature-256")
    if not verify_signature(settings.FB_APP_SECRET, body, signature):
        raise HTTPException(403, "Invalid signature")
    data = await request.json()
    # iterate entries
    for entry in data.get("entry", []):
        for msg in entry.get("messaging", []):
            await process_messaging_event(msg)
    return {"status": "ok"}
