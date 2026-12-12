"""API introspection must expose usable parameters without losing rate handling."""

import inspect

import pytest

from lboxdlib.actions import likes


def test_like_review_exposes_the_forwarded_argument_contract():
    assert likes.like_review.__name__ == "like_review"
    assert likes.like_review.__qualname__ == "like_review"
    signature = inspect.signature(likes.like_review)
    for name in ("min_rating", "max_rating"):
        parameter = signature.parameters[name]
        assert parameter.default is None
        assert parameter.kind is inspect.Parameter.KEYWORD_ONLY
    signature.bind(object(), 123, min_rating=4.0)


def test_like_review_still_forwards_arguments_and_returns_the_result(monkeypatch):
    marker = object()
    calls = []

    def like(session, target, **kwargs):
        calls.append((session, target, kwargs))
        return marker

    monkeypatch.setattr(likes, "_like_review", like)
    session = object()
    assert likes.like_review(session, 123, min_rating=4.0) is marker
    assert calls == [(session, 123, {"min_rating": 4.0})]


def test_like_review_still_promotes_rate_limit_errors(monkeypatch):
    def limited(*args, **kwargs):
        error = RuntimeError("rate limited")
        error.status_code = 429
        raise error

    monkeypatch.setattr(likes, "_like_review", limited)
    with pytest.raises(likes.RateLimitError) as error:
        likes.like_review(object(), 123)
    assert isinstance(error.value.__cause__, RuntimeError)
