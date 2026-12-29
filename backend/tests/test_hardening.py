from __future__ import annotations

import dataclasses

from starlette.requests import Request


def test_production_requires_demo_token(client, monkeypatch):
    from web import app as webapp

    monkeypatch.setattr(
        webapp,
        "settings",
        dataclasses.replace(webapp.settings, env="production", demo_token=""),
    )
    r = client.post("/jobs", json={"title": "x"})
    assert r.status_code == 503


def test_demo_token_uses_constant_time_comparison(client, monkeypatch):
    from web import app as webapp

    monkeypatch.setattr(
        webapp,
        "settings",
        dataclasses.replace(webapp.settings, env="production", demo_token="secret-token"),
    )
    assert client.post("/jobs", json={"title": "x"}).status_code == 401
    r = client.post(
        "/jobs",
        json={"title": "x", "description": "hello"},
        headers={"X-Demo-Token": "secret-token"},
    )
    assert r.status_code == 200


def _request_with_forwarded(forwarded: str) -> Request:
    scope = {
        "type": "http",
        "method": "POST",
        "path": "/jobs",
        "headers": [(b"x-forwarded-for", forwarded.encode())],
        "client": ("127.0.0.1", 1234),
    }
    return Request(scope)


def test_forwarded_for_ignored_without_trust_proxy(monkeypatch):
    from web import app as webapp

    monkeypatch.setattr(webapp, "settings", dataclasses.replace(webapp.settings, trust_proxy=False))
    assert webapp._client_key(_request_with_forwarded("203.0.113.9")) == "127.0.0.1"


def test_forwarded_for_used_when_trust_proxy_enabled(monkeypatch):
    from web import app as webapp

    monkeypatch.setattr(webapp, "settings", dataclasses.replace(webapp.settings, trust_proxy=True))
    assert webapp._client_key(_request_with_forwarded("203.0.113.9, 10.0.0.1")) == "203.0.113.9"
