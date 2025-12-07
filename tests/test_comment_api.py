import pytest
from server import app as flask_app  # uses the same app used in dev :contentReference[oaicite:2]{index=2}


@pytest.fixture
def app():
    return flask_app


@pytest.fixture
def client(app):
    return app.test_client()


def _create_task(client):
    resp = client.post(
        "/api/tasks",
        json={"title": "Task for comments", "description": "test"},
    )
    assert resp.status_code in (200, 201)
    data = resp.get_json()
    return data["id"]


def test_comment_crud_flow(client):
    task_id = _create_task(client)

    # Create comment
    resp = client.post(f"/api/tasks/{task_id}/comments", json={"text": "hello"})
    assert resp.status_code == 201
    created = resp.get_json()
    comment_id = created["id"]
    assert created["task_id"] == task_id
    assert created["text"] == "hello"

    # List comments
    resp = client.get(f"/api/tasks/{task_id}/comments")
    assert resp.status_code == 200
    comments = resp.get_json()
    assert isinstance(comments, list)
    assert any(c["id"] == comment_id for c in comments)

    # Update comment
    resp = client.put(f"/api/comments/{comment_id}", json={"text": "updated"})
    assert resp.status_code == 200
    updated = resp.get_json()
    assert updated["text"] == "updated"

    # Delete comment
    resp = client.delete(f"/api/comments/{comment_id}")
    assert resp.status_code == 204

    # Verify deletion
    resp = client.get(f"/api/tasks/{task_id}/comments")
    assert resp.status_code == 200
    comments = resp.get_json()
    ids = {c["id"] for c in comments}
    assert comment_id not in ids
