"""Fetch full review text through Letterboxd's preferred-language log-entry API."""

from __future__ import annotations

import re
from dataclasses import replace

from lboxdlib.fetchers.reading import ReadError, letterboxd_url, validate_read
from lboxdlib.models.typedefs import ReviewSummary
from lboxdlib.parsers.review_details import review_from_log_entry


def normalize_language(value: str) -> str:
    if not isinstance(value, str) or not re.fullmatch(
        r"[A-Za-z]{2,3}(?:[-_][A-Za-z0-9]{2,8})*", value
    ):
        raise ValueError("Use a language such as en-US, en_US or fr")
    parts = value.replace("_", "-").split("-")
    return "-".join(
        [
            parts[0].lower(),
            *[
                part.upper() if len(part) == 2 else part.title() if len(part) == 4 else part.lower()
                for part in parts[1:]
            ],
        ]
    )


def _html_details(session, listed):
    from lboxdlib.fetchers.reviews import _detail_url, _matches_review, fetch_reviews

    if not listed or not listed.reviewUrl:
        raise ReadError("Review details are unavailable", "REVIEW_UNAVAILABLE")
    requested = _detail_url(listed.reviewUrl)
    if requested is None:
        raise ValueError("Use a specific member review URL")
    try:
        results = fetch_reviews(session, requested, pages=1, full_reviews=True)
    except Exception as error:
        if getattr(getattr(error, "response", None), "status_code", None) in {404, 410}:
            return replace(listed, isFullReview=False)
        raise
    for detail in results:
        if _matches_review(listed, detail, requested, detail.reviewUrl or ""):
            return detail
    return replace(listed, isFullReview=False)


def fetch_review_details(
    session, review: ReviewSummary | str, *, preferred_language="en-US"
) -> ReviewSummary:
    """Read a review object, short log-entry ID, or specific review URL.

    The API's review.text is the language-selected HTML; review.lbml retains
    the original. Numeric viewing IDs are not converted into log-entry IDs.
    A missing API resource can use the same session's HTML detail path. Auth,
    access and rate-limit failures are reported without an anonymous retry.
    """
    language = normalize_language(preferred_language)
    listed = review if isinstance(review, ReviewSummary) else None
    if listed is not None:
        entry_id = listed.reviewLid
        if not entry_id:
            listed = _html_details(session, listed)
            entry_id = listed.reviewLid
    elif isinstance(review, str) and re.fullmatch(r"[A-Za-z0-9]+", review):
        entry_id = review
    elif isinstance(review, str):
        if review.startswith("viewing:"):
            raise ValueError("Use a short log-entry ID, not a viewing UID")
        listed = _html_details(
            session, ReviewSummary(None, None, None, None, reviewUrl=letterboxd_url(review))
        )
        entry_id = listed.reviewLid
    else:
        raise TypeError("Supply a review, a short log-entry ID, or a review URL")
    if not entry_id:
        return replace(listed, preferredLanguage=language)
    if not re.fullmatch(r"[A-Za-z0-9]+", entry_id):
        raise ValueError("Use a short log-entry ID, not a viewing UID")
    response = session.get(
        f"https://letterboxd.com/api/v0/log-entry/{entry_id}",
        params={"preferredLanguage": language},
        headers={"Accept": "application/json"},
        timeout=30,
    )
    if response.status_code in {404, 405, 410}:
        return replace(_html_details(session, listed), preferredLanguage=language)
    validate_read(response)
    try:
        payload = response.json()
        if not isinstance(payload, dict) or payload.get("id") != entry_id:
            raise ValueError("The response did not match the requested log-entry ID")
        return review_from_log_entry(payload, listed=listed, preferred_language=language)
    except (ValueError, TypeError, KeyError) as error:
        raise ReadError(f"Invalid review detail response: {error}") from error


__all__ = ["fetch_review_details", "normalize_language"]
