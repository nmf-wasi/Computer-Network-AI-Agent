def register_and_login(client, name):
    client.post("/api/users/create_user", json={
        "username": name, "email": f"{name}@example.com", "password": "pass12345"})
    res = client.post("/api/users/login", data={"username": name, "password": "pass12345"})
    return {"Authorization": f"Bearer {res.json()['access_token']}"}


def test_ask_without_token(client):
    assert client.post("/ask", json={"question": "hi"}).status_code == 401


def test_ask_logged_in(client, monkeypatch):
    fake = {"answer": "hi", "from_notes": False, "pages": []}
    monkeypatch.setattr("app.src.main.ask", lambda question: fake)
    headers = register_and_login(client, "wasi")
    res = client.post("/ask", json={"question": "hi"}, headers=headers)
    assert res.status_code == 200
    assert res.json() == fake


def test_user_cannot_read_another_profile(client):
    register_and_login(client, "first")
    headers = register_and_login(client, "second")
    assert client.get("/api/users/1", headers=headers).status_code == 403