"""Offline contracts for cookie login and isolated anonymous routing."""

from types import SimpleNamespace

import pytest

from lboxdlib import auth


class Cookies:
    def __init__(self, values=None):
        self.values = dict(values or {})

    def get(self, name):
        return self.values.get(name)

    def set(self, name, value, **metadata):
        self.values[name] = value

    @property
    def jar(self):
        return [SimpleNamespace(name=name, value=value, domain=".letterboxd.com", path="/", secure=True) for name, value in self.values.items()]


class Session:
    def __init__(self, values=None):
        self.cookies = Cookies(values)
        self.headers = {}
        self.calls = []
        self.closed = False

    def request(self, method, url, **kwargs):
        self.calls.append((method, url, kwargs))
        if url == auth.SIGNIN_URL:
            self.cookies.set("com.xk72.webparts.csrf", "anonymous-fixture-token")
        return SimpleNamespace(status_code=200, url=url, raise_for_status=lambda: None)

    def get(self, url, **kwargs):
        return self.request("GET", url, **kwargs)

    def close(self):
        self.closed = True


def authenticated_session():
    return Session({"letterboxd.signed.in.as": "fixture-account", "com.xk72.webparts.csrf": "fixture-token"})


def fail_if_called(*args, **kwargs):
    raise AssertionError("Unexpected credential prompt or login")


def test_noninteractive_missing_cookies_never_prompt(monkeypatch, tmp_path):
    monkeypatch.setattr(auth, "prompt_login", fail_if_called)
    monkeypatch.setattr(auth, "lb_login", fail_if_called)
    with pytest.raises(FileNotFoundError):
        auth.ensure_session(tmp_path / "missing.json", auto=False)


def test_valid_cookie_store_precedes_credentials_without_network_login(monkeypatch, tmp_path):
    path = tmp_path / "fixture-cookies.json"
    auth.save_cookie_list(auth.session_to_cookie_list(authenticated_session()), path)
    monkeypatch.setattr(auth, "new_session", Session)
    monkeypatch.setattr(auth, "prompt_login", fail_if_called)
    monkeypatch.setattr(auth, "lb_login", fail_if_called)
    with auth.ensure_session(path, auto=False, username="another-account", password="fixture-only") as session:
        assert session.signed_in_user == "fixture-account"
        assert session.csrf == "fixture-token"
        assert session.raw.calls == []


def test_explicit_force_login_renews_a_valid_store_through_ensure_session(monkeypatch, tmp_path):
    path = tmp_path / "session.json"
    auth.save_cookie_list(auth.session_to_cookie_list(authenticated_session()), path)
    calls = []
    def login(username, password, cookie_path):
        calls.append((username,password,cookie_path))
        raw = authenticated_session()
        raw.cookies.set("letterboxd.signed.in.as","new-member")
        return raw
    monkeypatch.setattr(auth,"lb_login",login)
    monkeypatch.setattr(auth,"load_lb_session_from_cookies",fail_if_called)
    with auth.ensure_session(path,auto=False,username="new-member",password="fixture",force_login=True) as session:
        assert session.signed_in_user == "new-member"
    assert calls == [("new-member","fixture",path)]


def test_force_login_requires_explicit_credentials_when_unattended(tmp_path):
    with pytest.raises(ValueError,match="requires username/password"):
        auth.ensure_session(tmp_path / "session.json",auto=False,force_login=True)
    with pytest.raises(ValueError,match="anonymous"):
        auth.ensure_session(tmp_path / "session.json",anonymous=True,force_login=True)


def test_wrapping_raw_session_does_not_persist_and_refresh_is_cookie_only(tmp_path):
    raw = authenticated_session()
    path = tmp_path / "not-written.json"
    session = auth.LBoxdSession.from_session(raw, json_path=path, save=False)
    raw.cookies.set("com.xk72.webparts.csrf", "rotated-fixture-token")
    assert session.csrf == "fixture-token"
    session.refresh()
    assert session.csrf == "rotated-fixture-token"
    assert raw.calls == []
    assert not path.exists()
    session.close()
    assert raw.closed


def test_permanent_anonymous_mode_skips_cookie_file_and_primes_once(monkeypatch, tmp_path):
    path = tmp_path / "existing.json"
    path.write_text("not valid cookie JSON")
    monkeypatch.setattr(auth, "new_session", Session)
    monkeypatch.setattr(auth, "load_lb_session_from_cookies", fail_if_called)
    monkeypatch.setattr(auth, "prompt_login", fail_if_called)
    with auth.ensure_session(path, auto=False, anonymous=True) as session:
        session.get("https://letterboxd.com/films/")
        session.get("https://letterboxd.com/films/by/rating/")
        assert [url for _, url, _ in session.raw.calls].count(auth.SIGNIN_URL) == 1
        assert session.signed_in_user is None
        assert session.csrf == "anonymous-fixture-token"
        with pytest.raises(RuntimeError, match="no authenticated session"):
            session.set_anonymous(False)


def test_temporary_anonymous_mode_removes_credentials_and_restores_identity(monkeypatch, tmp_path):
    monkeypatch.setattr(auth, "new_session", Session)
    raw = authenticated_session()
    raw.headers["Authorization"] = "fixture-header"
    session = auth.LBoxdSession.from_session(raw, json_path=tmp_path / "unused.json")
    session.set_anonymous(True)
    session.get(
        "https://letterboxd.com/films/", cookies={"account": "fixture"}, auth=("fixture", "fixture"),
        headers={"Cookie": "fixture", "Authorization": "fixture", "X-Trace": "retained"},
    )
    anonymous = session.raw
    _, _, kwargs = anonymous.calls[-1]
    assert "cookies" not in kwargs and "auth" not in kwargs
    assert "Cookie" not in kwargs["headers"] and "Authorization" not in kwargs["headers"]
    assert kwargs["headers"]["X-Trace"] == "retained"
    assert anonymous.headers == {}
    assert session.signed_in_user is None and not session.authenticated
    assert raw.calls == []
    session.set_anonymous(False)
    assert session.raw is raw and session.authenticated
    assert session.signed_in_user == "fixture-account" and session.csrf == "fixture-token"
    session.close()
    assert raw.closed and anonymous.closed


def test_forced_anonymous_priming_does_not_change_authenticated_routing(monkeypatch, tmp_path):
    monkeypatch.setattr(auth, "new_session", Session)
    raw = authenticated_session()
    with auth.LBoxdSession.from_session(raw, json_path=tmp_path / "unused.json") as session:
        session.prime_anonymous(force=True)
        assert session.raw is raw and session.authenticated
        assert session.signed_in_user == "fixture-account"
        assert raw.calls == []


def test_new_session_keeps_browser_impersonation(monkeypatch):
    calls = []
    sentinel = object()

    def create(**kwargs):
        calls.append(kwargs)
        return sentinel

    monkeypatch.setattr(auth.requests, "Session", create)
    assert auth.new_session() is sentinel
    assert calls == [{"impersonate": "chrome"}]
