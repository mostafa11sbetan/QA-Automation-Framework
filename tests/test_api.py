"""API tests against JSONPlaceholder, a public fake REST API."""
import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
pytestmark = pytest.mark.api


def test_get_post():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=20)
    assert response.status_code == 200
    assert "application/json" in response.headers["Content-Type"]
    post = response.json()
    assert post["id"] == 1
    assert isinstance(post["title"], str) and post["title"]
    assert isinstance(post["userId"], int)


def test_filter_posts():
    response = requests.get(f"{BASE_URL}/posts", params={"userId": 1}, timeout=20)
    assert response.status_code == 200
    posts = response.json()
    assert isinstance(posts, list) and posts
    assert all(post["userId"] == 1 for post in posts)


def test_create_post_simulated():
    payload = {"title": "QA demo", "body": "Automated test", "userId": 1}
    response = requests.post(f"{BASE_URL}/posts", json=payload, timeout=20)
    assert response.status_code == 201
    post = response.json()
    assert isinstance(post["id"], int)
    assert all(post[key] == value for key, value in payload.items())


def test_missing_post():
    response = requests.get(f"{BASE_URL}/posts/999999", timeout=20)
    assert response.status_code == 404
