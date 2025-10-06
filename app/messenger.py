import requests

from .config import settings

BASE_URL = f"https://graph.facebook.com/v{settings.FB_GRAPH_API_VERSION}/me/messages"


def send_text_message(psid: str, text: str):
    payload = {
        "recipient": {"id": psid},
        "message": {"text": text}
    }
    params = {"access_token": settings.FB_PAGE_ACCESS_TOKEN}
    resp = requests.post(BASE_URL, json=payload, params=params, timeout=10)
    resp.raise_for_status()
    return resp.json()

# quick replies example:


def send_quick_replies(psid: str, text: str, replies: list):
    quick = [{"content_type": "text", "title": r, "payload": r}
             for r in replies]
    payload = {"recipient": {"id": psid}, "message": {
        "text": text, "quick_replies": quick}}
    return requests.post(BASE_URL, json=payload, params={"access_token": settings.FB_PAGE_ACCESS_TOKEN}).json()
