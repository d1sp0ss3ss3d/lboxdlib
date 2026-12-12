"""Read public lists with ordered partial films and per-occurrence notes."""

from __future__ import annotations

import re
from urllib.parse import urlsplit, urlunsplit

from lboxdlib.fetchers.pages import parse_pagination
from lboxdlib.fetchers.reading import ReadError, letterboxd_url, positive_pages, read_html
from lboxdlib.models.lists import SearchPage
from lboxdlib.parsers.lists import extract_list, extract_lists


def fetch_lists(session, url: str, *, pages: int | None = 1) -> SearchPage:
    positive_pages(pages)
    result = SearchPage()
    current = letterboxd_url(url)
    visited = set()
    while current:
        if current in visited:
            raise ReadError("List pagination repeated a page")
        visited.add(current)
        html = read_html(session, current)
        result.items.extend(extract_lists(html))
        result.pages_fetched += 1
        next_href = parse_pagination(html).next_href
        current = letterboxd_url(next_href) if next_href else None
        result.next_url = current
        if pages is not None and result.pages_fetched >= pages:
            break
    return result


def fetch_list(session, url: str, *, pages: int | None = 1):
    positive_pages(pages)
    parts = urlsplit(letterboxd_url(url))
    match = re.fullmatch(
        r"/([^/]+)/list/([^/]+)/(?:detail/)?(?:page/(\d+)/)?", parts.path.rstrip("/") + "/"
    )
    if not match:
        raise ValueError("Use a member's Letterboxd list URL")
    canonical = f"https://letterboxd.com/{match[1]}/list/{match[2]}/"
    path = f"/{match[1]}/list/{match[2]}/detail/" + (f"page/{match[3]}/" if match[3] else "")
    current = urlunsplit((parts.scheme, parts.netloc, path, parts.query, ""))
    result = None
    visited = set()
    positions = set()
    while current:
        if current in visited:
            raise ReadError("List pagination repeated a page")
        visited.add(current)
        html = read_html(session, current)
        parsed = extract_list(html, canonical)
        if result is None:
            result = parsed
        else:
            result.entries.extend(parsed.entries)
        for entry in parsed.entries:
            if entry.position in positions:
                raise ReadError("List pagination repeated an entry position")
            positions.add(entry.position)
        result.pages_fetched += 1
        next_href = parse_pagination(html).next_href
        current = letterboxd_url(next_href) if next_href else None
        if current and not urlsplit(current).path.startswith(f"/{match[1]}/list/{match[2]}/"):
            raise ReadError("List pagination left the requested list")
        result.next_url = current
        if pages is not None and result.pages_fetched >= pages:
            break
    return result


__all__ = ["fetch_list", "fetch_lists"]
