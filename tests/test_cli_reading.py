"""Offline contracts for the additive CLI-oriented read APIs."""

import json
from pathlib import Path
from unittest.mock import patch

import pytest

from lboxdlib import SearchManager, fetch_friend_reviews, fetch_list
from lboxdlib.fetchers.pages import fetch_next_cursored_page
from lboxdlib.fetchers.reading import ReadError, letterboxd_url
from lboxdlib.parsers.lists import extract_list


def poster(lid="AbC", index=0):
    return f'''<div class="react-component" data-component-class="LazyPoster"
    data-list-index="{index}" data-item-name="Alien (1979)" data-item-link="/film/alien/"
    data-postered-identifier='{{"lid":"{lid}","uid":"film:123"}}'></div>'''


def list_html(index=0, next_page=False, lid="AbC"):
    next_link = (
        '<div class="pagination"><div class="paginate-nextprev"><a class="next" href="/alice/list/faves/detail/page/2/">Next</a></div></div>'
        if next_page
        else ""
    )
    return f"""<html><head><title>List</title></head><body><h1 class="site-logo">Letterboxd</h1>
    <h1 class="title-1">Favourites</h1><div class="list-title-intro"><div class="body-text"><p>A <em>great</em> list.</p></div></div>
    <article class="list-detailed-entry" data-object-id="filmListEntry:{index}">{poster(lid, index)}
    <span class="list-number">{index + 1}</span><div class="body"><div class="body-text"><p>Entry <b>{index}</b></p></div></div></article>
    <div class="poster-list-overlapped"><a class="poster-list-link">{poster("sidebar", 99)}</a></div>{next_link}</body></html>"""


class Response:
    def __init__(self, text, url="https://letterboxd.com/", status=200, payload=None):
        self.text, self.url, self.status_code, self.payload = text, url, status, payload
        self.headers = {}

    def raise_for_status(self):
        if self.status_code >= 400:
            raise RuntimeError(f"HTTP {self.status_code}")

    def json(self):
        return self.payload


class Session:
    signed_in_user = "me"
    anonymous = False

    def __init__(self, responses):
        self.responses = iter(responses)
        self.calls = []
        self.cookies = {
            "com.xk72.webparts.csrf": "fake-csrf",
            "letterboxd.signed.in.as": "me",
        }

    def get(self, url, **kwargs):
        self.calls.append((url, kwargs))
        return next(self.responses)


def test_list_details_notes_positions_and_partial_objects():
    details = extract_list(list_html(), "https://letterboxd.com/alice/list/faves/")
    assert details.name == "Favourites"
    assert details.owner == "alice"
    assert details.description == "A great list."
    assert "<em>great</em>" in details.description_html
    assert details.ranked is True
    assert [entry.position for entry in details.entries] == [0]
    assert details.entries[0].notes == "Entry 0"
    assert "<b>0</b>" in details.entries[0].notes_html
    assert details.entries[0].film.lid == "AbC"
    assert details.entries[0].film.filmId == "123"
    assert details.entries[0].film.imdb_id is None
    assert details.to_dict()["entries"][0]["film"]["lid"] == "AbC"


def test_list_pagination_and_repeated_films_keep_occurrence_notes():
    session = Session([Response(list_html(next_page=True)), Response(list_html(index=1))])
    details = fetch_list(session, "/alice/list/faves/", pages=None)
    assert details.complete
    assert len(details.entries) == 2
    assert [entry.notes for entry in details.entries] == ["Entry 0", "Entry 1"]
    assert all("/detail/" in url for url, _ in session.calls)
    bounded = fetch_list(
        Session([Response(list_html(next_page=True))]), "/alice/list/faves/", pages=1
    )
    assert not bounded.complete
    assert bounded.next_url.endswith("/page/2/")


def test_list_scan_rejects_repeated_positions_and_invalid_pages():
    session = Session([Response(list_html(next_page=True)), Response(list_html())])
    with pytest.raises(ReadError, match="repeated an entry"):
        fetch_list(session, "/alice/list/faves/", pages=None)
    with pytest.raises(ValueError):
        fetch_list(Session([]), "/alice/list/faves/", pages=0)
    with pytest.raises(ValueError):
        letterboxd_url("https://letterboxd.com.evil.invalid/alice/list/foo/")


FAVES = "https://letterboxd.com/alice/list/faves/"


def grid_html(*indexes, next_page=None):
    """A grid page: bare posters, no entry wrappers and no notes."""
    next_link = (
        '<div class="pagination"><div class="paginate-nextprev">'
        f'<a class="next" href="/alice/list/faves/page/{next_page}/">Next</a></div></div>'
        if next_page
        else ""
    )
    posters = "".join(f"<li>{poster(index=index)}</li>" for index in indexes)
    return f'<h1 class="title-1">Favourites</h1><ul>{posters}</ul>{next_link}'


def refused():
    response = Response("<title>Just a moment...</title>", status=403)
    response.headers = {"cf-mitigated": "challenge"}
    return response


def read(responses, url="/alice/list/faves/", **kwargs):
    session = Session(responses)
    details = fetch_list(session, url, **kwargs)
    return details, [called.removeprefix(FAVES) for called, _ in session.calls]


def positions(details):
    return [entry.position for entry in details.entries]


def test_detail_read_reports_notes_available():
    details, calls = read([Response(list_html())])
    assert calls == ["detail/"]
    assert details.notes_available
    assert details.to_dict()["notes_available"] is True
    assert details.to_dict()["entries"][0]["notes_available"] is True


def test_refused_first_page_reads_whole_list_from_grid():
    details, calls = read(
        [refused(), Response(grid_html(0, 1, next_page=2)), Response(grid_html(2))], pages=None
    )
    # The refused page is not retried and no further detail page is requested.
    assert calls == ["detail/", "", "page/2/"]
    assert positions(details) == [0, 1, 2]
    assert details.complete
    assert details.url == FAVES
    assert details.pages_fetched == 2
    assert not details.notes_available
    assert details.to_dict()["notes_available"] is False


def test_refused_later_page_keeps_notes_already_read_when_grid_lines_up():
    details, calls = read(
        [
            Response(list_html(next_page=True)),
            refused(),
            Response(grid_html(1, next_page=3)),
            Response(grid_html(2)),
        ],
        pages=None,
    )
    assert calls == ["detail/", "detail/page/2/", "page/2/", "page/3/"]
    assert positions(details) == [0, 1, 2]
    assert details.entries[0].notes == "Entry 0"
    assert [entry.notes_available for entry in details.entries] == [True, False, False]
    assert not details.notes_available


@pytest.mark.parametrize("misaligned", [(0,), (2, 3), ()])
def test_refused_later_page_rereads_from_grid_when_pages_do_not_line_up(misaligned):
    details, calls = read(
        [
            Response(list_html(next_page=True)),
            refused(),
            Response(grid_html(*misaligned)),
            Response(grid_html(0, 1, next_page=2)),
            Response(grid_html(2, 3)),
        ],
        pages=None,
    )
    assert calls == ["detail/", "detail/page/2/", "page/2/", "", "page/2/"]
    assert positions(details) == [0, 1, 2, 3]
    assert details.pages_fetched == 2
    assert not any(entry.notes_available for entry in details.entries)


def test_refused_read_started_on_a_later_page_does_not_guess_at_misaligned_grid():
    session = Session(
        [
            Response(list_html(index=5).replace("</body>", """<div class="pagination">
            <div class="paginate-nextprev"><a class="next" href="/alice/list/faves/detail/page/3/">
            </a></div></div></body>""")),
            refused(),
            Response(grid_html(9)),
        ]
    )
    with pytest.raises(ReadError, match="does not continue") as caught:
        fetch_list(session, FAVES + "detail/page/2/", pages=None)
    assert caught.value.code == "ACCESS_DENIED"


def test_refused_bounded_reads_resume_on_the_grid():
    first, calls = read([refused(), Response(grid_html(0, 1, next_page=2))], pages=1)
    assert calls == ["detail/", ""]
    assert positions(first) == [0, 1]
    assert not first.complete
    assert first.next_url == FAVES + "page/2/"
    second, calls = read([Response(grid_html(2))], first.next_url, pages=1)
    assert calls == ["page/2/"]
    assert positions(second) == [2]
    assert second.complete


def test_bounded_detail_read_can_resume_after_a_refusal():
    first, _ = read([Response(list_html(next_page=True))], pages=1)
    assert first.next_url == FAVES + "detail/page/2/"
    second, calls = read([refused(), Response(grid_html(1))], first.next_url, pages=1)
    assert calls == ["detail/page/2/", "page/2/"]
    assert positions(second) == [1]
    assert not second.notes_available


def test_fallback_keeps_the_query():
    _, calls = read([refused(), Response(grid_html(0))], FAVES + "?filters=hide-watched")
    assert calls == ["detail/?filters=hide-watched", "?filters=hide-watched"]


@pytest.mark.parametrize("status,code", [(429, "RATE_LIMIT"), (401, "AUTH_REQUIRED")])
@pytest.mark.parametrize("before", [[], [refused]])
def test_other_list_errors_still_raise(status, code, before):
    session = Session([make() for make in before] + [Response("", status=status)])
    with pytest.raises(ReadError) as caught:
        fetch_list(session, FAVES)
    assert caught.value.code == code
    assert len(session.calls) == len(before) + 1


def test_refused_grid_page_raises():
    session = Session([refused(), refused()])
    with pytest.raises(ReadError) as caught:
        fetch_list(session, FAVES)
    assert caught.value.code == "ACCESS_DENIED"
    assert len(session.calls) == 2


def test_missing_title_is_not_an_empty_list():
    with pytest.raises(ValueError, match="list title"):
        fetch_list(Session([Response("<h1>Sign in</h1>")]), "/alice/list/faves/")


def test_search_types_encoding_and_cursor():
    list_card = '<article class="list-summary" data-person="alice" data-film-list-id="42"><h2><a href="/alice/list/a/">A list</a></h2><span>12 films</span></article>'
    session = Session(
        [
            Response(f'<ul class="results" data-cursor="second"><li>{list_card}</li></ul>'),
            Response(
                '<ul class="results" data-cursor=""><li><div class="person-summary"><h3><a href="/alice/">Alice</a></h3></div></li></ul>'
            ),
        ]
    )
    manager = SearchManager(session)
    first = manager.search_lists("a/b & café")
    assert first.items[0].name == "A list"
    assert first.items[0].film_count == 12
    assert first.next_cursor == "second"
    assert "/s/search/lists/a%2Fb%20%26%20caf%C3%A9/" in session.calls[0][0]
    assert "?adult&" in session.calls[0][0]
    page = manager.search_members("Alice", cursor="second", adult=False)
    assert page.items[0].slug == "alice"
    assert "cursor=second" in session.calls[1][0]
    assert "adult" not in session.calls[1][0]
    assert not page.has_more


def test_review_search_and_no_secret_response_fields():
    html = (Path(__file__).parent / "fixtures/activity_review_entry.html").read_text()
    session = Session([Response(f'<ul data-cursor=""><li>{html}</li></ul>')])
    result = SearchManager(session).search_reviews("great")
    assert result.items[0].reviewText == "A strong recent favorite."
    assert "csrf" not in json.dumps(result.to_dict())


def test_anonymous_cursor_search_primes_before_reading_csrf():
    session = Session([Response('<ul data-cursor=""></ul>')])
    session.anonymous = True
    session.cookies = {}

    def prime():
        session.cookies["com.xk72.webparts.csrf"] = "primed"

    session.prime_anonymous = prime
    fetch_next_cursored_page(session, "/search/lists/alien/?adult")
    assert "__csrf=primed" in session.calls[0][0]


@pytest.mark.parametrize(
    "response,code",
    [
        (Response("", status=429), "RATE_LIMIT"),
        (Response("", status=403), "ACCESS_DENIED"),
        (Response("Sign in", url="https://letterboxd.com/sign-in/"), "AUTH_REQUIRED"),
    ],
)
def test_read_errors_are_not_empty_searches(response, code):
    with pytest.raises(ReadError) as caught:
        SearchManager(Session([response])).search_lists("alien")
    assert caught.value.code == code


def test_autocomplete_retains_json_and_rejects_api_failure():
    film = {
        "lid": "AbC",
        "uid": "film:123",
        "name": "Alien",
        "slug": "alien",
        "url": "/film/alien/",
        "releaseYear": 1979,
        "directors": [{"name": "Ridley Scott"}],
    }
    manager = SearchManager(
        Session([Response("", payload={"result": True, "csrf": "secret", "data": [film]})])
    )
    result = manager.search_films("Alien")
    assert result[0].director_names == ["Ridley Scott"]
    assert result[0].filmId == "123"
    with pytest.raises(ReadError):
        SearchManager(Session([Response("", payload={"result": False, "data": []})])).search_films(
            "Alien"
        )


def test_recent_friends_excludes_review_references_and_own_reviews():
    fixtures = Path(__file__).parent / "fixtures"
    html = (fixtures / "activity_review_entry.html").read_text() + (
        fixtures / "activity_liked_review_reference.html"
    ).read_text()
    with patch(
        "lboxdlib.fetchers.friend_reviews.fetch_activity_html_pages", return_value=[html]
    ) as fetch:
        result = fetch_friend_reviews(Session([]))
    assert len(result.items) == 1
    assert result.items[0].owner == "friend"
    assert fetch.call_args.kwargs["activity_filter_preset"] == "reviews"
    assert result.next_cursor
    session = Session([])
    session.signed_in_user = None
    with pytest.raises(ReadError):
        fetch_friend_reviews(session)


def test_film_friend_reviews_follow_csi_more_and_preserve_numbered_url():
    html = (Path(__file__).parent / "fixtures/activity_review_entry.html").read_text()
    html = html.replace("/friend/film/great-film/", "/friend/film/great-film/2/")
    session = Session(
        [
            Response(
                '<div data-src="/csi/film/great-film/friend-reviews/?esiAllowUser=true"></div>'
            ),
            Response('<h2><a href="/film/great-film/reviews/by/friends/">More</a></h2>' + html),
            Response(html),
        ]
    )
    result = fetch_friend_reviews(session, film_url="/film/great-film/", pages=None)
    assert len(result.items) == 1
    assert result.items[0].reviewUrl.endswith("/2/")
    assert not result.has_more
    assert len(session.calls) == 3


FRIEND_FILM_SHELL = '<div data-src="/csi/film/great-film/friend-reviews/?esiAllowUser=true"></div>'
FRIEND_FILM_ROUTE = "/me/friends/film/great-film/reviews/by/activity/"


def friend_review_html(viewing, next_href=None):
    html = (Path(__file__).parent / "fixtures/activity_review_entry.html").read_text()
    html = html.replace("/friend/film/great-film/", f"/friend/film/great-film/{viewing}/")
    if next_href:
        html += (
            '<div class="pagination"><div class="paginate-nextprev">'
            f'<a class="next" href="{next_href}">Next</a></div></div>'
        )
    return html


def friend_preview_html(more_href, viewing=1):
    return f'<h2><a href="{more_href}">More</a></h2>' + friend_review_html(viewing)


@pytest.mark.parametrize("username", ["me", "Me"])
def test_film_friend_reviews_follow_signed_in_member_route(username):
    page_two = FRIEND_FILM_ROUTE + "page/2/"
    session = Session(
        [
            Response(FRIEND_FILM_SHELL),
            Response(friend_preview_html(FRIEND_FILM_ROUTE)),
            Response(friend_review_html(1, next_href=page_two)),
            Response(friend_review_html(2)),
        ]
    )
    session.signed_in_user = username
    result = fetch_friend_reviews(session, film_url="/film/great-film/", pages=None)
    # Viewing 1 is in both the preview and the full listing.
    assert [item.reviewUrl.rsplit("/", 2)[1] for item in result.items] == ["1", "2"]
    assert result.pages_fetched == 3
    assert result.next_url is None
    assert [url for url, _ in session.calls[2:]] == [
        "https://letterboxd.com" + FRIEND_FILM_ROUTE,
        "https://letterboxd.com" + page_two,
    ]


def test_film_friend_reviews_resume_on_signed_in_member_route():
    page_two = FRIEND_FILM_ROUTE + "page/2/"
    first = fetch_friend_reviews(
        Session([Response(FRIEND_FILM_SHELL), Response(friend_preview_html(FRIEND_FILM_ROUTE))]),
        film_url="/film/great-film/",
    )
    assert first.next_url == "https://letterboxd.com" + FRIEND_FILM_ROUTE
    session = Session(
        [Response(FRIEND_FILM_SHELL), Response(friend_review_html(2, next_href=page_two))]
    )
    second = fetch_friend_reviews(session, film_url="/film/great-film/", next_url=first.next_url)
    assert session.calls[1][0] == first.next_url
    assert second.items[0].reviewUrl.endswith("/2/")
    assert second.next_url == "https://letterboxd.com" + page_two


@pytest.mark.parametrize("resume", [False, True])
@pytest.mark.parametrize(
    "target",
    [
        "/me/friends/film/other-film/reviews/by/activity/",
        "/me/friends/film/great-film-2/reviews/by/activity/",
        "/someone/friends/film/great-film/reviews/by/activity/",
        "/me/film/great-film/reviews/by/activity/",
        "/x/me/friends/film/great-film/reviews/",
        "/film/other-film/reviews/",
        "/me/friends/film/great-film/reviews/../../other-film/reviews/",
        "https://letterboxd.com/me/friends/film/great-film/reviews/../../other-film/reviews/",
        "/me/friends/film/great-film/reviews/%2e%2e/%2E%2e/other-film/reviews/",
        "https://example.com/me/friends/film/great-film/reviews/by/activity/",
        "//example.com/me/friends/film/great-film/reviews/by/activity/",
    ],
)
def test_film_friend_reviews_reject_foreign_continuations(target, resume):
    responses = [Response(FRIEND_FILM_SHELL)]
    if not resume:
        responses.append(Response(friend_preview_html(target)))
    session = Session(responses)
    with pytest.raises(ValueError, match="left the selected film|Use a Letterboxd URL"):
        fetch_friend_reviews(
            session,
            film_url="/film/great-film/",
            pages=None,
            next_url=target if resume else None,
        )
    # The rejected page is never requested.
    assert len(session.calls) == len(responses)


def test_expired_private_activity_read_is_not_an_empty_friend_feed():
    session = Session([Response("Sign in", url="https://letterboxd.com/sign-in/")])
    with pytest.raises(ReadError) as caught:
        fetch_friend_reviews(session)
    assert caught.value.code == "AUTH_REQUIRED"


def test_friend_fragment_inherits_film_context_from_shell():
    html = (Path(__file__).parent / "fixtures/activity_review_entry.html").read_text()
    # Film-specific fragments omit the poster and title; the enclosing film
    # shell is the authoritative context for those rows.
    from bs4 import BeautifulSoup

    soup = BeautifulSoup(html, "lxml")
    soup.select_one('[data-component-class="LazyPoster"]').decompose()
    soup.select_one(".inline-production-masthead").decompose()
    soup.select_one("article.production-viewing").insert(
        0,
        BeautifulSoup(
            '<a class="context" href="/friend/film/great-film/2/">Review by Friend</a>', "lxml"
        ),
    )
    # The parser resolves review links from an attribution context anchor.
    soup.select_one("a.context")["class"] = ["context"]
    attribution = soup.select_one(".attribution-detail")
    attribution.append(soup.select_one("a.context"))
    shell = '<meta property="og:title" content="Great Film (2024)"><div data-src="/csi/film/great-film/friend-reviews/"></div>'
    result = fetch_friend_reviews(
        Session([Response(shell), Response(str(soup))]), film_url="/film/great-film/"
    )
    assert result.items[0].filmName == "Great Film"
    assert result.items[0].filmYear == 2024
