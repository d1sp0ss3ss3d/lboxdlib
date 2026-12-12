"""Shared validation for read-only list/search/review operations."""

from __future__ import annotations

import re
from urllib.parse import urljoin, urlsplit, urlunsplit

BASE_URL = "https://letterboxd.com"


class ReadError(RuntimeError):
    def __init__(self, message: str, code: str = "READ_ERROR"):
        super().__init__(message)
        self.code = code


def letterboxd_url(value: str) -> str:
    parts = urlsplit(urljoin(BASE_URL, value))
    if (
        parts.scheme not in {"https", "http"}
        or parts.hostname not in {"letterboxd.com", "www.letterboxd.com"}
        or parts.username
        or parts.password
        or parts.port
    ):
        raise ValueError("Use a Letterboxd URL or path")
    return urlunsplit(("https", "letterboxd.com", parts.path, parts.query, ""))


def validate_read(response, *, protected=False) -> str:
    status = response.status_code
    url = str(getattr(response, "url", "") or "")
    html = response.text
    if status == 429:
        raise ReadError(
            "Letterboxd rate limited this request; the operation was stopped", "RATE_LIMIT"
        )
    if (
        status == 401
        or "/sign-in/" in url
        or (
            protected
            and re.search(
                r"(?:please|must|need to)\s+(?:sign|log)\s*in", re.sub("<[^>]+>", " ", html), re.I
            )
        )
    ):
        raise ReadError("Sign in again to read this resource", "AUTH_REQUIRED")
    if status == 403 or re.search(r"<title>\s*(?:Just a moment|Attention Required)", html, re.I):
        raise ReadError(
            "Letterboxd denied this request or returned a browser challenge", "ACCESS_DENIED"
        )
    response.raise_for_status()
    return html


def read_html(session, url: str, *, protected=False) -> str:
    return validate_read(session.get(letterboxd_url(url), timeout=30), protected=protected)


def positive_pages(pages):
    if pages is not None and (isinstance(pages, bool) or not isinstance(pages, int) or pages < 1):
        raise ValueError("pages must be positive or None")
