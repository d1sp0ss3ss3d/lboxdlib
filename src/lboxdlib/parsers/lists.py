"""Parse public list summaries, detailed entries and their authored notes."""

from __future__ import annotations

import re
from urllib.parse import urljoin, urlsplit

from bs4 import BeautifulSoup

from lboxdlib.models.lists import ListDetails, ListEntry, ListSummary
from lboxdlib.parsers.films import extract_films, is_list_preview_lazy_poster

BASE_URL = "https://letterboxd.com"


def _text(node):
    return node.get_text(" ", strip=True) if node else None


def _html(node):
    return node.decode_contents().strip() if node else None


def extract_lists(html: str) -> list[ListSummary]:
    soup = BeautifulSoup(html, "lxml")
    records = []
    seen = set()
    for node in soup.select("article.list-summary, section.list-summary, .list-summary"):
        link = node.select_one(
            "h2 a[href*='/list/'], h3 a[href*='/list/'], .name a[href*='/list/'], a.list-title"
        )
        link = (
            link
            if link is not None
            else node.select_one("a[href*='/list/']:not(.poster-list-link)")
        )
        if link is None:
            link = node.select_one("a[href*='/list/']")
        if link is None:
            continue
        url = urljoin(BASE_URL, link["href"])
        if url in seen:
            continue
        seen.add(url)
        owner = node.get("data-person") or urlsplit(url).path.strip("/").split("/")[0]
        title = (
            _text(link)
            or _text(node.select_one("h2, h3"))
            or urlsplit(url).path.strip("/").split("/")[-1]
        )
        description = node.select_one(".list-description, .body-text")
        count_node = node.select_one(".value, .film-count, .list-count")
        match = re.search(r"([\d,]+)\s*(?:films?|entries)", node.get_text(" ", strip=True), re.I)
        count = re.sub(r"\D", "", _text(count_node) or "") if count_node else ""
        records.append(
            ListSummary(
                url,
                title,
                owner,
                int(match[1].replace(",", "")) if match else int(count) if count else None,
                node.get("data-film-list-id"),
                _text(description),
                _html(description),
            )
        )
    return records


def extract_list(html: str, url: str) -> ListDetails:
    soup = BeautifulSoup(html, "lxml")
    title = soup.select_one("h1.title-1, .list-header h1, .list-title")
    if title is None:
        raise ValueError("The response does not contain a Letterboxd list title")
    description = soup.select_one(
        ".list-title-intro .body-text, .list-intro .body-text, .list-description, #list-description, .list-description-container .body-text"
    )
    count = soup.select_one("[data-film-count]")
    count_match = re.search(r"([\d,]+)\s+films?", soup.title.get_text() if soup.title else "", re.I)
    result = ListDetails(
        url=url,
        name=_text(title) or "",
        owner=urlsplit(url).path.strip("/").split("/")[0],
        film_count=int(count["data-film-count"])
        if count and str(count["data-film-count"]).isdigit()
        else int(count_match[1].replace(",", ""))
        if count_match
        else None,
        description=_text(description),
        description_html=_html(description),
        ranked=bool(
            soup.select_one(
                ".list-number, .listitem .list-number, .list-detailed-entry .list-number, .poster-list.-ranked, .poster-grid.-ranked"
            )
        ),
    )
    for node in soup.select("article.list-detailed-entry, li.film-list-entry"):
        poster = node.select_one('[data-component-class="LazyPoster"][data-list-index]')
        if poster is None:
            poster = node.select_one('[data-component-class="LazyPoster"]')
        if poster is None:
            continue
        films = extract_films(str(poster))
        if len(films) != 1:
            raise ValueError("Could not identify a list entry film")
        index = poster.get("data-list-index")
        if index is None or not str(index).isdigit():
            raise ValueError("List entry is missing its source position")
        notes = node.select_one(
            ".film-notes, .list-entry-notes, .notes, .body-text, .js-list-entry-notes"
        )
        result.entries.append(
            ListEntry(
                int(index),
                films[0],
                _text(notes),
                _html(notes),
                node.get("data-object-id") or node.get("id"),
            )
        )
    # Grid pages have neither entry wrappers nor notes. fetch_list prefers detailed pages.
    if not result.entries:
        for poster in soup.select('[data-component-class="LazyPoster"][data-list-index]'):
            if is_list_preview_lazy_poster(poster):
                continue
            films = extract_films(str(poster))
            if len(films) == 1:
                result.entries.append(
                    ListEntry(int(poster["data-list-index"]), films[0], notes_available=False)
                )
    return result


__all__ = ["extract_lists", "extract_list"]
