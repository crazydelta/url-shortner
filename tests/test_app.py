import requests
import time

BASE = "http://localhost:5001"

def test_health():
    r = requests.get(BASE + "/")
    assert r.status_code == 200
    assert "URL Shortener Service" in r.text

def test_shorten_and_redirect():
    original_url = "https://example.com"
    r = requests.post(BASE + "/api/shorten", json={"url": original_url})
    assert r.status_code == 201
    short_code = r.json().get("short_code")

    redirect = requests.get(f"{BASE}/{short_code}", allow_redirects=False)
    assert redirect.status_code in (301, 302)
    assert redirect.headers["Location"] == original_url

def test_invalid_url():
    r = requests.post(BASE + "/api/shorten", json={"url": "invalid-url"})
    assert r.status_code == 400

def test_stats():
    r = requests.post(BASE + "/api/shorten", json={"url": "https://google.com"})
    short_code = r.json().get("short_code")
    requests.get(f"{BASE}/{short_code}")  # trigger click

    r2 = requests.get(f"{BASE}/api/stats/{short_code}")
    assert r2.status_code == 200
    data = r2.json()
    assert data["clicks"] >= 1
    assert "created_at" in data

def test_not_found():
    r = requests.get(BASE + "/api/stats/xyz123")
    assert r.status_code == 404
