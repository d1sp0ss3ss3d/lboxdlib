"""Read a language-aware log-entry response as a ReviewSummary."""

from __future__ import annotations

from dataclasses import replace
from urllib.parse import urljoin, urlsplit

from bs4 import BeautifulSoup

from lboxdlib.models.typedefs import FilmSummary, ReviewSummary


def review_from_log_entry(
    payload: dict, *, listed: ReviewSummary | None = None, preferred_language: str | None = None
) -> ReviewSummary:
    if not isinstance(payload, dict) or not isinstance(payload.get("review"), dict):
        raise ValueError("The log entry has no written review")
    entry_id = payload.get("id")
    if not isinstance(entry_id, str) or not entry_id:
        raise ValueError("The log entry has no short ID")
    if listed and listed.reviewLid and listed.reviewLid != entry_id:
        raise ValueError("The log-entry ID does not match the selected review")
    owner = payload.get("owner") or {}
    if (
        listed
        and listed.owner
        and owner.get("username")
        and listed.owner.casefold() != owner["username"].casefold()
    ):
        raise ValueError("The log-entry owner does not match the selected review")
    film = payload.get("film") or {}
    film_lid = film.get("id") or (payload.get("production") or {}).get("id")
    if listed and listed.filmLid and film_lid and listed.filmLid != film_lid:
        raise ValueError("The log-entry film does not match the selected review")
    result = replace(listed) if listed else ReviewSummary(None, None, None, None)
    result.reviewLid = entry_id
    result.owner = owner.get("username") or result.owner
    result.ownerDisplayName = owner.get("displayName") or result.ownerDisplayName or result.owner
    result.filmLid = film_lid or result.filmLid
    result.filmName = film.get("name") or result.filmName
    result.filmYear = film.get("releaseYear") or result.filmYear
    if film.get("id") or film.get("lid"):
        # Optional film enrichment must not prevent reading the review itself
        # when an older/minimal response omits fields required by its model.
        try:
            result.film = FilmSummary.from_dict(film)
        except (KeyError, TypeError, ValueError):
            pass
        if result.film is not None:
            result.filmUid = result.film.uid or result.filmUid
    film_url = next(
        (link.get("url") for link in film.get("links", []) if link.get("type") == "letterboxd"),
        None,
    )
    if film_url and urlsplit(film_url).path.startswith("/film/"):
        result.filmSlug = urlsplit(film_url).path.strip("/").split("/")[1]
    if not result.reviewUrl:
        result.reviewUrl = next(
            (
                link.get("url")
                for link in payload.get("links", [])
                if link.get("type") == "letterboxd"
            ),
            None,
        )
    if result.reviewUrl:
        result.reviewUrl = urljoin("https://letterboxd.com", result.reviewUrl)
        result.isNumberedReview = (
            urlsplit(result.reviewUrl).path.rstrip("/").split("/")[-1].isdigit()
        )
    details = payload["review"]
    translated = details.get("text")
    original = details.get("lbml")
    if not isinstance(translated, str):
        translated = original if isinstance(original, str) else None
    if translated is None:
        raise ValueError("The log entry did not provide review text")
    result.reviewHtml = translated
    result.reviewText = BeautifulSoup(translated, "lxml").get_text("\n", strip=True)
    result.reviewLbml = original if isinstance(original, str) else None
    result.originalReviewText = (
        BeautifulSoup(original, "lxml").get_text("\n", strip=True)
        if isinstance(original, str)
        else None
    )
    result.reviewLanguage = details.get("languageCode")
    result.originalLanguage = details.get("originalLanguageCode")
    result.translatedBy = details.get("translatedBy")
    result.preferredLanguage = preferred_language
    result.isFullReview = not details.get("truncated", False)
    if payload.get("rating") is not None:
        result.rating = payload["rating"]
        result.ratingText = "★" * int(result.rating) + ("½" if result.rating % 1 else "")
    result.likedFilm = payload.get("like", result.likedFilm)
    result.likesCount = payload.get("likeCount", result.likesCount)
    result.commentsCount = payload.get("commentCount", result.commentsCount)
    result.date = (payload.get("diaryDetails") or {}).get("diaryDate") or result.date
    if isinstance(payload.get("tags"), list) and all(
        isinstance(tag, str) for tag in payload["tags"]
    ):
        result.tags = payload["tags"].copy()
    return result


__all__ = ["review_from_log_entry"]
