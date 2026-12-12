import json
from types import SimpleNamespace

import pytest

from lboxdlib import ListManager, ListSummary
from lboxdlib.fetchers.reading import ReadError


def session_for(payload):
    calls = []

    def post(url, **kwargs):
        calls.append((url, kwargs))
        return SimpleNamespace(
            status_code=200,
            url=url,
            text=json.dumps(payload),
            json=lambda: payload,
            raise_for_status=lambda: None,
        )

    return SimpleNamespace(signed_in_user="member", post=post), calls


def test_personal_list_manager_remains_one_request_and_does_not_scrape():
    record = {
        "id": 42,
        "name": "Priority",
        "numEntries": 25,
        "boxdItCode": "AbC",
        "link": "https://letterboxd.com/member/list/priority/",
        "position": None,
    }
    session, calls = session_for({"publicLists": [record], "privateLists": []})
    public, private = ListManager(session).get_all_lists()
    summary = ListSummary.from_manager_record(public[0], owner="member")
    assert summary.url == record["link"] and summary.film_count == 25
    assert summary.list_id == "42" and summary.boxd_it_code == "AbC"
    assert private == []
    assert len(calls) == 1 and calls[0][0].endswith("/s/load-lists")


def test_missing_personal_list_payload_is_not_an_empty_success():
    session, _ = session_for({"result": False, "messages": ["Sign in"]})
    with pytest.raises(ReadError) as caught:
        ListManager(session).get_all_lists()
    assert caught.value.code == "AUTH_REQUIRED"
    with pytest.raises(ValueError, match="missing link"):
        ListSummary.from_manager_record({"id": 42, "name": "No link"}, owner="member")


def test_successfully_empty_personal_lists_are_allowed():
    session, calls = session_for({"publicLists": [], "privateLists": []})
    assert ListManager(session).get_all_lists() == ([], [])
    assert len(calls) == 1
