"""Native manager/hydrator checks through fake transport and the live response shape."""

import json
from types import SimpleNamespace

import pytest

from lboxdlib import FilmHydrator, ListManager, hydrate_lids
from lboxdlib.fetchers.film_details import fetch_film_details
from lboxdlib.fetchers.reading import ReadError
from lboxdlib.lists import HydrationError
from lboxdlib.models.typedefs import ListResponse


def response(data=None, *, text=None, status=200, lid=None):
    return SimpleNamespace(
        status_code=status,
        url="https://letterboxd.com/",
        headers={"x-letterboxd-identifier": lid} if lid else {},
        text=text if text is not None else json.dumps(data),
        json=lambda: data,
        raise_for_status=lambda: (
            None if status < 400 else (_ for _ in ()).throw(RuntimeError(f"HTTP {status}"))
        ),
    )


def film(lid):
    return {
        "id": lid,
        "name": f"Film {lid}",
        "releaseYear": 1985,
        "link": f"https://letterboxd.com/film/{lid}/",
        "links": [
            {"type": "imdb", "id": "tt1234567", "url": "https://www.imdb.com/title/tt1234567/"}
        ],
    }


class Session:
    def __init__(self, *, legacy=False):
        self.cookies = {"letterboxd.signed.in.as": "member", "com.xk72.webparts.csrf": "fixture"}
        self.headers = {}
        self.entries = ["Placeholder"]
        self.calls = []
        self.legacy = legacy
        self.add_count = 0
        self.fail_add = None
        self.fail_cleanup = False
        self.fail_film = None
        self.interrupt_film = None
        self.bad_cache = False

    def html(self):
        return (
            '<h1>Logo</h1><h1 class="title-1">generator-1</h1>'
            '<div id="userpanel" data-list-identifier=\'{"lid":"GeneratorLid"}\'></div>'
            + "".join(
                '<div class="react-component" data-component-class="LazyPoster" '
                f'data-list-index="{i}" '
                f'data-postered-identifier=\'{{"lid":"{lid}","uid":"film:{i + 1}"}}\' '
                f'data-item-name="Film {lid} (1985)" '
                f'data-item-link="/film/{lid}/" data-film-id="{i + 1}"></div>'
                for i, lid in enumerate(self.entries)
            )
        )

    def get(self, url, **kwargs):
        self.calls.append(("get", url, kwargs))
        if "/api/v0/production/" in url:
            lid = url.rsplit("/", 1)[-1]
            if lid == self.interrupt_film:
                raise KeyboardInterrupt()
            if lid == self.fail_film:
                return response({}, status=429)
            return response({**film(lid), "type": "Film", "links": []})
        if "/film/" in url:
            lid = url.strip("/").rsplit("/", 1)[-1]
            return response(
                text='<p class="text-footer">'
                '<a href="http://www.imdb.com/title/tt1234567/maindetails">IMDb</a>'
                '<a href="https://www.themoviedb.org/movie/1234/">TMDb</a></p>',
                lid=lid,
            )
        return response(text="bad cache page" if self.bad_cache and self.add_count else self.html())

    def patch(self, url, **kwargs):
        commands = kwargs["json"]["entries"]
        self.calls.append(("patch", url, commands))
        if commands[0]["action"] == "ADD":
            self.add_count += 1
            if self.add_count == self.fail_add:
                return response({}, status=429)
            self.entries.extend(cmd["film"] for cmd in commands)
        else:
            if self.fail_cleanup:
                raise RuntimeError("cleanup response lost")
            for cmd in commands:
                self.entries.pop(cmd["position"])
        return response(
            {
                "data": {
                    "id": "GeneratorLid",
                    "name": "generator-1",
                    "filmCount": len(self.entries),
                    "published": False,
                    "ranked": False,
                    "previewEntries": [
                        (
                            {"film": film(lid)}
                            if self.legacy
                            else {"entryId": f"e{i}", "production": {"id": lid}}
                        )
                        for i, lid in enumerate(self.entries[:12])
                    ],
                },
                "messages": [],
            }
        )


def test_actual_production_reference_shape_and_default_helper_restore_placeholder():
    session = Session()
    lm = ListManager(session)
    result = hydrate_lids(FilmHydrator(lm), ["FilmA"])
    assert result[0].imdb_id == "tt1234567" and result[0].tmdb_id == "1234"
    assert session.entries == ["Placeholder"]
    cached = lm.map["https://letterboxd.com/member/list/generator-1/"]
    assert cached["name"] == "generator-1" and len(cached["films"]) == 1
    requests = [call for call in session.calls if "/api/v0/production/" in call[1]]
    assert len(requests) == 1 and requests[0][2]["params"] == {"type": "Film"}


def test_native_helper_owns_25_film_batching_and_legacy_responses_need_no_detail_reads():
    session = Session(legacy=True)
    lids = [f"Film{i}" for i in range(25)]
    result = hydrate_lids(FilmHydrator(ListManager(session)), lids)
    assert [f.lid for f in result] == lids
    adds = [c[2] for c in session.calls if c[0] == "patch" and c[2][0]["action"] == "ADD"]
    removes = [c[2] for c in session.calls if c[0] == "patch" and c[2][0]["action"] == "DELETE"]
    assert list(map(len, adds)) == [11, 11, 3]
    assert [c["position"] for c in removes[0]] == list(range(11, 0, -1))
    assert session.entries == ["Placeholder"]
    assert not any("/api/v0/production/" in c[1] for c in session.calls)


def test_later_batch_failure_retains_completed_scope_and_stops():
    session = Session(legacy=True)
    session.fail_add = 2
    with pytest.raises(HydrationError) as caught:
        hydrate_lids(FilmHydrator(ListManager(session)), [f"Film{i}" for i in range(25)])
    assert caught.value.phase == "add" and caught.value.code == "RATE_LIMIT"
    assert len(caught.value.hydrated) == 11
    assert session.add_count == 2 and session.entries == ["Placeholder"]


def test_details_failure_keeps_completed_films_and_cleans_verified_temporary_entries():
    session = Session()
    session.fail_film = "FilmB"
    with pytest.raises(HydrationError) as caught:
        hydrate_lids(FilmHydrator(ListManager(session)), ["FilmA", "FilmB"])
    assert [film.lid for film in caught.value.hydrated] == ["FilmA"]
    assert caught.value.cleanup_completed and caught.value.code == "RATE_LIMIT"
    assert session.entries == ["Placeholder"]


def test_cleanup_failure_retains_metadata_without_retrying_the_write():
    session = Session(legacy=True)
    session.fail_cleanup = True
    with pytest.raises(HydrationError) as caught:
        hydrate_lids(FilmHydrator(ListManager(session)), ["FilmA"])
    assert caught.value.phase == "cleanup"
    assert [f.lid for f in caught.value.hydrated] == ["FilmA"]
    assert session.add_count == 1 and session.entries == ["Placeholder", "FilmA"]


def test_accepted_write_is_not_hidden_by_cache_refresh_failure():
    session = Session(legacy=True)
    session.bad_cache = True
    with pytest.warns(RuntimeWarning), pytest.raises(HydrationError) as caught:
        hydrate_lids(FilmHydrator(ListManager(session)), ["FilmA"])
    assert caught.value.phase == "cache refresh" and caught.value.cleanup_completed
    assert [f.lid for f in caught.value.hydrated] == ["FilmA"]
    assert session.entries == ["Placeholder"]


def test_interrupted_details_still_cleanup_and_retain_completed_metadata():
    session = Session()
    session.interrupt_film = "FilmB"
    with pytest.raises(KeyboardInterrupt) as caught:
        hydrate_lids(FilmHydrator(ListManager(session)), ["FilmA", "FilmB"])
    assert [f.lid for f in caught.value.hydrated] == ["FilmA"]
    assert session.entries == ["Placeholder"]


def test_partial_preview_model_does_not_invent_external_ids():
    payload = {
        "data": {
            "id": "List",
            "name": "A",
            "filmCount": 1,
            "published": False,
            "ranked": False,
            "previewEntries": [{"production": {"id": "FilmA"}}],
        }
    }
    film = ListResponse.from_dict(payload).data.previewEntries[0].film
    assert film.lid == "FilmA" and film.imdb_id is None


def test_film_page_identity_and_missing_ids_are_not_guessed():
    session = Session()
    old_get = session.get

    def get(url, **kwargs):
        if "/film/" in url:
            return response(text='<p class="text-footer">No links</p>', lid="FilmA")
        return old_get(url, **kwargs)

    session.get = get
    result = fetch_film_details(session, "FilmA")
    assert result.imdb_id is None and result.tmdb_id is None
    with pytest.raises(ReadError, match="identifier"):
        fetch_film_details(session, "FilmB")
