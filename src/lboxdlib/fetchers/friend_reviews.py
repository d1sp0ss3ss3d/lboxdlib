"""Recent authored reviews and a film's friends-only review listing."""

from __future__ import annotations

import re
from urllib.parse import unquote, urlencode, urlsplit

from bs4 import BeautifulSoup

from lboxdlib.fetchers.activity import fetch_activity_html_pages
from lboxdlib.fetchers.pages import parse_pagination
from lboxdlib.fetchers.reading import ReadError, letterboxd_url, positive_pages, read_html
from lboxdlib.fetchers.reviews import _hydrate_full_reviews
from lboxdlib.models.lists import SearchPage
from lboxdlib.models.typedefs import ReviewSummary
from lboxdlib.parsers.activity import ReviewActivity, extract_activity
from lboxdlib.parsers.reviews import _film_context_from_page, extract_reviews


def _is_film_friend_reviews_path(path: str, film_slug: str, username: str) -> bool:
    """Whether a path lists the selected film's reviews by this member's friends."""
    if any(unquote(part) in {".", ".."} for part in path.split("/")):
        return False
    if path.startswith(
        (f"/film/{film_slug}/reviews/", f"/csi/film/{film_slug}/friend-reviews/")
    ):
        return True
    # The full listing lives under the signed-in member. Usernames are
    # case-insensitive, and links use the lowercase form.
    member, _, rest = path.removeprefix("/").partition("/")
    return member.lower() == username.lower() and rest.startswith(
        f"friends/film/{film_slug}/reviews/"
    )


def fetch_friend_reviews(
    session,
    *,
    film_url: str | None = None,
    pages: int | None = 1,
    cursor: str | None = None,
    next_url: str | None = None,
    full_reviews: bool = False,
    preferred_language: str | None = None,
) -> SearchPage[ReviewSummary]:
    positive_pages(pages)
    if not session.signed_in_user:
        raise ReadError("Sign in to read friends' reviews", "AUTH_REQUIRED")
    result = SearchPage()
    if film_url is None:
        # Keep the library's activity routing and cursor handling. Likes/references
        # are parsed but never promoted to authored reviews.
        url = "https://letterboxd.com/activity/" + (
            "?" + urlencode({"after": cursor}) if cursor else ""
        )
        docs = fetch_activity_html_pages(
            session, url, pages=pages, activity_filter_preset="reviews"
        )
        for html in docs:
            soup = BeautifulSoup(html, "lxml")
            if soup.select_one('form[action*="login"]') and not soup.select_one(
                "[data-activity-id]"
            ):
                raise ReadError("Sign in again to read friends' reviews", "AUTH_REQUIRED")
            activities = extract_activity(html, session=session, hydrate_likes=False)
            for activity in activities:
                if (
                    not isinstance(activity, ReviewActivity)
                    or activity.ownerSlug == session.signed_in_user
                ):
                    continue
                film = activity.film
                result.items.append(
                    ReviewSummary(
                        owner=activity.ownerSlug,
                        ownerDisplayName=activity.ownerDisplayName,
                        filmSlug=film.slug if film else None,
                        filmName=film.name if film else None,
                        filmYear=film.year if film else None,
                        filmLid=film.lid if film else None,
                        filmUid=film.uid if film else None,
                        viewingUid=activity.viewingUid,
                        viewingId=activity.viewingId,
                        reviewLid=activity.reviewLid,
                        reviewUrl=letterboxd_url(activity.reviewUrl)
                        if activity.reviewUrl
                        else None,
                        date=activity.datetime,
                        rating=activity.rating,
                        ratingText=activity.ratingText,
                        reviewText=activity.reviewText,
                        reviewHtml=activity.reviewHtml,
                        fullTextUrl=activity.fullTextUrl,
                        tags=activity.tags,
                    )
                )
            rows = soup.select("[data-activity-id]")
            result.next_cursor = rows[-1].get("data-activity-id") if rows else None
            result.pages_fetched += 1
        if pages is None or len(docs) < pages:
            result.next_cursor = None
    else:
        film_url = letterboxd_url(film_url)
        slug = urlsplit(film_url).path.strip("/").split("/")
        if len(slug) != 2 or slug[0] != "film":
            raise ValueError("Use a Letterboxd film URL")
        shell = BeautifulSoup(read_html(session, film_url, protected=True), "lxml")
        context = _film_context_from_page(shell)
        title_meta = shell.select_one('meta[property="og:title"]')
        title_match = (
            re.fullmatch(r"(.+?)\s+\((\d{4})\)", title_meta.get("content", ""))
            if title_meta
            else None
        )
        if title_match:
            context.update(filmName=title_match[1], filmYear=int(title_match[2]))
        context["filmSlug"] = slug[1]
        if next_url:
            current = letterboxd_url(next_url)
        else:
            csi = shell.select_one('[data-src*="/friend-reviews/"]')
            if csi is None:
                raise ReadError("The film page did not expose its friends' reviews")
            current = letterboxd_url(csi["data-src"])
        visited = set()
        while current:
            if current in visited:
                raise ReadError("Friends' review pagination repeated a page")
            if not _is_film_friend_reviews_path(
                urlsplit(current).path, slug[1], session.signed_in_user
            ):
                raise ValueError("Friends' review continuation left the selected film")
            visited.add(current)
            html = read_html(session, current, protected=True)
            reviews = extract_reviews(html)
            for review in reviews:
                if review.filmSlug and review.filmSlug != slug[1]:
                    raise ReadError("Friends' reviews contained a different film")
                for name, value in context.items():
                    if value is not None and getattr(review, name) is None:
                        setattr(review, name, value)
            result.items.extend(reviews)
            result.pages_fetched += 1
            next_href = parse_pagination(html).next_href
            if next_href is None and "/csi/" in current:
                soup = BeautifulSoup(html, "lxml")
                more = soup.select_one('a[href*="/reviews/"]')
                next_href = more.get("href") if more else None
            current = letterboxd_url(next_href) if next_href else None
            result.next_url = current
            if pages is not None and result.pages_fetched >= pages:
                break
        # The CSI preview overlaps its full listing. Keep separate repeat viewings.
        unique = {}
        for review in result.items:
            key = review.reviewUrl or review.viewingUid
            if key is None:
                raise ReadError("A friend review had no stable identity")
            unique.setdefault(key, review)
        result.items = list(unique.values())
    if full_reviews:
        _hydrate_full_reviews(session, result.items, verbose=False, preferred_language=preferred_language)
    return result


__all__ = ["fetch_friend_reviews"]
