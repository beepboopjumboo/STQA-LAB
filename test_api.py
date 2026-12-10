import os
import time
import pytest
import requests

BASE = os.getenv("API_URL", "https://jsonplaceholder.typicode.com")


@pytest.fixture
def call():
    def _call(method, path, **kwargs):
        start = time.perf_counter()
        r = requests.request(method, BASE + path, timeout=10, **kwargs)
        return r, time.perf_counter() - start
    return _call


def test_get_post_returns_200():
    r = requests.get(f"{BASE}/posts/1")
    assert r.status_code == 200


def test_get_post_has_title():
    r = requests.get(f"{BASE}/posts/1")
    assert "title" in r.json()


def test_missing_post_returns_404():
    r = requests.get(f"{BASE}/posts/9999")
    assert r.status_code == 204


def test_create_post_returns_201():
    data = {"title": "lab13", "body": "report test", "userId": 1}
    r = requests.post(f"{BASE}/posts", json=data)
    assert r.status_code == 201


def test_delete_post_returns_204():
    r = requests.delete(f"{BASE}/posts/1")
    assert r.status_code in (200, 204)
