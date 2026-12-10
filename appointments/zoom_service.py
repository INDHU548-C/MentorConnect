import os
import requests
from requests.auth import HTTPBasicAuth


def get_zoom_access_token():
    account_id = os.getenv("ZOOM_ACCOUNT_ID")
    client_id = os.getenv("ZOOM_CLIENT_ID")
    client_secret = os.getenv("ZOOM_CLIENT_SECRET")

    if not all([account_id, client_id, client_secret]):
        raise ValueError("Zoom credentials are missing.")

    url = "https://zoom.us/oauth/token"

    response = requests.post(
    url,
    data={
        "grant_type": "account_credentials",
        "account_id": account_id,
    },
    auth=HTTPBasicAuth(client_id, client_secret),
    headers={"Content-Type": "application/x-www-form-urlencoded"},
    timeout=30,
)

    if response.status_code != 200:
       raise Exception(
    f"Zoom authentication failed: HTTP {response.status_code} - {response.text}"
)
    return response.json()["access_token"]
def create_zoom_meeting(topic, start_time, duration=30):
    token = get_zoom_access_token()

    url = "https://api.zoom.us/v2/users/me/meetings"

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }

    data = {
        "topic": topic,
        "type": 2,
        "start_time": start_time,
        "duration": duration,
        "timezone": "Asia/Kolkata",
    }

    response = requests.post(
        url,
        headers=headers,
        json=data,
        timeout=30,
    )

    if response.status_code not in (200, 201):
        raise Exception(f"Zoom meeting creation failed: {response.text}")

    meeting = response.json()

    return {
        "meeting_id": meeting["id"],
        "join_url": meeting["join_url"],
    }