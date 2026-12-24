"""Read public lists with ordered partial films and per-occurrence notes."""

from __future__ import annotations

import re
from urllib.parse import urlsplit, urlunsplit

from lboxdlib.fetchers.pages import parse_pagination
from lboxdlib.fetchers.reading import ReadError, letterboxd_url, positive_pages, read_html
from lboxdlib.models.lists import ListDetails, SearchPage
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


def fetch_list(session, url: str, *, pages: int | None = 1) -> ListDetails:
    """Read a list from its detail pages, or its grid pages if those are refused.

    Letterboxd often answers detail pages with a browser challenge. A refused page
    is not retried; the read moves to the ordinary grid pages, which carry the
    same entries and positions but no notes. ``notes_available`` on the result
    and on each entry says whether ``notes=None`` really means there is no note.

    A grid URL for a later page (``/list/<slug>/page/2/``) is read from the grid,
    so continuing from a fallback's ``next_url`` does not repeat or skip entries.
    """
    positive_pages(pages)
    parts = urlsplit(letterboxd_url(url))
    match = re.fullmatch(
        r"(/[^/]+/list/[^/]+/)(detail/)?(?:page/(\d+)/)?", parts.path.rstrip("/") + "/"
    )
    if not match:
        raise ValueError("Use a member's Letterboxd list URL")
    base, detail, page = match.groups()
    canonical = f"https://letterboxd.com{base}"
    first_page = int(page or 1) == 1
    path = base + ("detail/" if detail or first_page else "") + (f"page/{page}/" if page else "")
    current = urlunsplit((parts.scheme, parts.netloc, path, parts.query, ""))
    first_url = current
    result = None
    visited = set()
    positions = set()
    switched = False
    while current:
        if current in visited:
            raise ReadError("List pagination repeated a page")
        visited.add(current)
        try:
            html = read_html(session, current)
        except ReadError as error:
            if error.code != "ACCESS_DENIED" or f"{base}detail/" not in current:
                raise
            current = _grid_url(current, base)
            switched = True
            continue
        parsed = extract_list(html, canonical)
        if switched and result is not None:
            # The two page kinds may split a list differently. Join them only if
            # this page starts exactly where the detail pages stopped.
            switched = False
            if not parsed.entries or parsed.entries[0].position != max(positions, default=-1) + 1:
                if not first_page:
                    raise ReadError(
                        "Letterboxd refused a detail page and the grid page does not "
                        "continue from it; read the list again from its first page",
                        "ACCESS_DENIED",
                    )
                current = _grid_url(first_url, base)
                result = None
                visited.clear()
                positions.clear()
                continue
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
        if current and not urlsplit(current).path.startswith(base):
            raise ReadError("List pagination left the requested list")
        result.next_url = current
        if pages is not None and result.pages_fetched >= pages:
            break
    return result


def _grid_url(url: str, base: str) -> str:
    return url.replace(f"{base}detail/", base, 1)


__all__ = ["fetch_list", "fetch_lists"]
