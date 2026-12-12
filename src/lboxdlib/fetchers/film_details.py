"""Resolve current production references for the native film hydrator."""

from __future__ import annotations

import re
from urllib.parse import urlsplit

from bs4 import BeautifulSoup

from lboxdlib.fetchers.reading import ReadError, letterboxd_url, validate_read
from lboxdlib.models.typedefs import FilmSummary, Link


def fetch_film_details(session, lid: str) -> FilmSummary:
    """Read production JSON, filling omitted external links from its film page.

    Current list previews contain production IDs instead of expanded films.
    The production endpoint returns metadata but may omit legacy external links.
    Neither path creates account data or changes the supplied session routing.
    """
    if not isinstance(lid, str) or not re.fullmatch(r"[A-Za-z0-9]+", lid):
        raise ValueError("Use a case-sensitive Letterboxd film lid")
    response = session.get(
        f"https://letterboxd.com/api/v0/production/{lid}",
        params={"type": "Film"},
        headers={"Accept": "application/json"},
        timeout=30,
    )
    validate_read(response)
    data = response.json()
    if (
        not isinstance(data, dict)
        or data.get("id") != lid
        or data.get("type", "Film") not in {"Film", "FilmSummary"}
    ):
        raise ReadError("Production details did not match the requested film")
    film = FilmSummary.from_dict(data)
    if film.imdb_id and film.tmdb_id:
        return film
    if not film.url:
        raise ReadError("Production details did not provide a film URL")
    url = letterboxd_url(film.url)
    response = session.get(url, timeout=30)
    validate_read(response)
    identifier = response.headers.get("x-letterboxd-identifier")
    soup = BeautifulSoup(response.text, "lxml")
    canonical = soup.select_one('meta[property="og:url"]')
    if identifier:
        if identifier != lid:
            raise ReadError("Film page identifier did not match the requested film")
    elif canonical is None or urlsplit(canonical.get("content", "")).path != urlsplit(url).path:
        raise ReadError("Could not verify the film page identity")
    for node in soup.select("p.text-footer a[href]"):
        href = node["href"]
        parts = urlsplit(href)
        match = re.fullmatch(r"/title/(tt\d+)(?:/.*)?", parts.path)
        if parts.hostname in {"imdb.com", "www.imdb.com"} and match and not film.imdb_id:
            film.links.append(Link("imdb", match[1], f"https://www.imdb.com/title/{match[1]}/"))
        match = re.fullmatch(r"/movie/(\d+)/?", parts.path)
        if (
            parts.hostname in {"themoviedb.org", "www.themoviedb.org"}
            and match
            and not film.tmdb_id
        ):
            film.links.append(
                Link("tmdb", match[1], f"https://www.themoviedb.org/movie/{match[1]}/")
            )
    return film
