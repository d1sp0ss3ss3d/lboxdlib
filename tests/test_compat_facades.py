"""The documented facades preserve the behavior and identity of current APIs."""

from importlib import import_module
from pathlib import Path
from types import SimpleNamespace

import pytest


@pytest.mark.parametrize(
    ("facade_name", "implementation_name"),
    [("fetch", "fetchers"), ("parse", "parsers"), ("select", "selectors")],
)
def test_facades_keep_existing_objects_and_exports(facade_name, implementation_name):
    facade = import_module(f"lboxdlib.{facade_name}")
    implementation = import_module(f"lboxdlib.{implementation_name}")
    assert set(implementation.__all__) <= set(facade.__all__)
    for name in implementation.__all__:
        assert getattr(facade, name) is getattr(implementation, name)


def test_facade_fetch_uses_the_supplied_session_and_parser():
    from lboxdlib.fetch import fetch_diary
    from lboxdlib.parse import extract_diary

    html = Path(__file__).with_name("fixtures").joinpath("diary_page.html").read_text()
    calls = []

    def get(url):
        calls.append(url)
        return SimpleNamespace(text=html, raise_for_status=lambda: None)

    assert fetch_diary(SimpleNamespace(get=get), "/fixture/diary/", pages=1) == extract_diary(html)
    assert calls == ["https://letterboxd.com/fixture/diary/page/1/"]


def test_facade_activity_types_match_offline_parser_results():
    from lboxdlib.parse import DiaryActivity, ReviewActivity, ReviewReferenceActivity, extract_activity

    fixtures = Path(__file__).with_name("fixtures")
    for name, record_type in [
        ("activity_diary_entry.html", DiaryActivity),
        ("activity_review_entry.html", ReviewActivity),
        ("activity_liked_review_reference.html", ReviewReferenceActivity),
    ]:
        records = extract_activity((fixtures / name).read_text(), hydrate_likes=False)
        assert records and all(isinstance(record, record_type) for record in records)


def test_facade_selector_calls_the_current_implementation(monkeypatch):
    from lboxdlib.parse import extract_activity
    from lboxdlib.select import select_rated_viewings

    implementation = import_module("lboxdlib.selectors.rated_viewings")
    html = Path(__file__).with_name("fixtures").joinpath("activity_review_entry.html").read_text()
    records = extract_activity(html, hydrate_likes=False)
    monkeypatch.setattr(implementation, "_fetch_raw_items", lambda *args, **kwargs: records)
    result = select_rated_viewings(object(), min_rating=4.0, stop_page=1)
    assert result.total_matched == 1
    assert result.items[0].rating == 4.0
