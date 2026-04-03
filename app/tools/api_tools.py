import httpx


def call_external_api(base_url: str, payload: dict) -> dict:
    with httpx.Client(timeout=10.0) as client:
        response = client.post(f"{base_url.rstrip('/')}/sync", json=payload)
        response.raise_for_status()
        return response.json()
