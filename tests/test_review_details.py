"""Offline contracts for language-aware, read-only review details."""

import json
from unittest.mock import patch

import pytest

from lboxdlib import fetch_review_details, review_from_log_entry
from lboxdlib.fetchers.reading import ReadError
from lboxdlib.models.typedefs import ReviewSummary


def payload():
    return {
        "id": "AbC",
        "owner": {"username": "Friend", "displayName": "Friend"},
        "production": {"id": "FilmLid"},
        "film": {
            "id": "FilmLid",
            "name": "A film",
            "releaseYear": 2026,
            "links": [
                {
                    "type": "letterboxd",
                    "id": "FilmLid",
                    "url": "https://letterboxd.com/film/a-film/",
                }
            ],
        },
        "links": [{"type": "letterboxd", "url": "https://letterboxd.com/friend/film/a-film/2/"}],
        "rating": 4.5,
        "like": True,
        "likeCount": 9,
        "commentCount": 0,
        "diaryDetails": {"diaryDate": "2026-12-06"},
        "review": {
            "lbml": "<p>مراجعة أصلية</p>",
            "text": "<p>A readable translation.</p>",
            "originalLanguageCode": "ar",
            "languageCode": "en",
            "translatedBy": "Google",
            "translatable": True,
            "truncated": False,
        },
        "tags": ["cinema"],
    }


class Response:
    def __init__(self, body=None, status=200, url="https://letterboxd.com/api/v0/log-entry/AbC"):
        self.body = body or payload()
        self.status_code, self.url = status, url
        self.text = json.dumps(self.body)

    def json(self):
        return self.body

    def raise_for_status(self):
        if self.status_code >= 400:
            raise RuntimeError(f"HTTP {self.status_code}")


class Session:
    def __init__(self, response):
        self.response, self.calls = response, []

    def get(self, url, **kwargs):
        self.calls.append((url, kwargs))
        return self.response


def test_api_text_is_the_translation_and_lbml_remains_original():
    listed = ReviewSummary(
        "friend",
        "Friend",
        "a-film",
        "A film",
        reviewLid="AbC",
        reviewUrl="/friend/film/a-film/2/",
        viewingId=123,
        viewingUid="viewing:123",
    )
    result = review_from_log_entry(payload(), listed=listed, preferred_language="en-US")
    assert result.reviewText == "A readable translation."
    assert "مراجعة أصلية" in result.originalReviewText
    assert result.reviewHtml == "<p>A readable translation.</p>"
    assert result.reviewLanguage == "en"
    assert result.originalLanguage == "ar"
    assert result.translatedBy == "Google"
    assert result.viewingId == 123
    assert result.reviewLid == "AbC"
    assert result.isNumberedReview and result.reviewUrl.endswith("/2/")
    assert result.isFullReview and result.ratingText == "★★★★½"
    assert ReviewSummary.from_dict(result.to_dict()).originalReviewText == result.originalReviewText


def test_request_uses_normalized_preferred_language_and_library_session():
    session = Session(Response())
    result = fetch_review_details(session, "AbC", preferred_language="en_US")
    url, kwargs = session.calls[0]
    assert url == "https://letterboxd.com/api/v0/log-entry/AbC"
    assert kwargs["params"] == {"preferredLanguage": "en-US"}
    assert kwargs["headers"] == {"Accept": "application/json"}
    assert result.preferredLanguage == "en-US"
    assert len(session.calls) == 1


@pytest.mark.parametrize(
    "code,expected", [(429, "RATE_LIMIT"), (401, "AUTH_REQUIRED"), (403, "ACCESS_DENIED")]
)
def test_api_auth_access_and_rate_failures_stop_without_html_retry(code, expected):
    session = Session(Response(status=code))
    with (
        patch("lboxdlib.fetchers.reviews.fetch_reviews") as html,
        pytest.raises(ReadError) as caught,
    ):
        fetch_review_details(session, "AbC")
    assert caught.value.code == expected
    html.assert_not_called()
    assert len(session.calls) == 1


def test_absent_api_can_use_full_html_with_original_numbered_identity():
    review = ReviewSummary(
        "friend",
        "Friend",
        "a-film",
        "A film",
        reviewLid="AbC",
        reviewUrl="/friend/film/a-film/2/",
        reviewText="Original",
        isFullReview=True,
    )
    session = Session(Response(status=404))
    with patch("lboxdlib.fetchers.reviews.fetch_reviews", return_value=[review]):
        result = fetch_review_details(session, review, preferred_language="en-US")
    assert result.reviewText == "Original" and result.reviewUrl.endswith("/2/")
    assert result.translatedBy is None and result.preferredLanguage == "en-US"


def test_untranslated_and_truncated_responses_are_not_mislabeled():
    data = payload()
    data["review"].update(
        languageCode="ar", translatedBy=None, text=data["review"]["lbml"], truncated=True
    )
    result = fetch_review_details(Session(Response(data)), "AbC", preferred_language="en-US")
    assert not result.isFullReview
    assert result.translatedBy is None and result.reviewLanguage == "ar"


def test_wrong_identity_or_viewing_id_is_not_silently_converted():
    with pytest.raises(ReadError, match="log-entry ID"):
        fetch_review_details(Session(Response()), "DifferentId")
    with pytest.raises(TypeError):
        fetch_review_details(Session(Response()), 123)
    with pytest.raises(ValueError, match="owner"):
        review_from_log_entry(
            payload(), listed=ReviewSummary("someone", "Someone", None, None, reviewLid="AbC")
        )


def test_existing_full_reviews_path_can_request_the_preferred_language():
    from lboxdlib.fetchers.reviews import _hydrate_full_reviews

    listed = ReviewSummary("friend", "Friend", None, None, reviewLid="AbC")
    rows = [listed]
    _hydrate_full_reviews(Session(Response()), rows, verbose=False, preferred_language="en-US")
    assert rows[0].reviewText == "A readable translation."
    assert rows[0].translatedBy == "Google"


def test_detail_film_retains_external_ids_and_roundtrips_as_a_native_model():
    data = payload()
    data["film"]["links"].extend(
        [
            {"type": "imdb", "id": "tt1234567", "url": "https://www.imdb.com/title/tt1234567/"},
            {"type": "tmdb", "id": "1234", "url": "https://www.themoviedb.org/movie/1234"},
        ]
    )
    result = review_from_log_entry(data)
    restored = ReviewSummary.from_dict(result.to_dict())
    film = restored.to_film_summary()
    assert film.lid == "FilmLid" and film.imdb_id == "tt1234567" and film.tmdb_id == "1234"
    assert result.to_dict()["film"]["links"] == data["film"]["links"]


def test_partial_review_film_is_available_without_losing_its_identity():
    review = ReviewSummary(
        "friend", "Friend", "a-film", "A film", filmLid="FilmLid", filmUid="film:123"
    )
    film = review.to_film_summary()
    assert film.lid == "FilmLid" and film.filmId == "123"
    assert film.imdb_id is None and film.url == "https://letterboxd.com/film/a-film/"


def test_optional_incomplete_film_payload_does_not_break_review_reading():
    data = payload()
    del data["film"]["links"][0]["id"]
    review = review_from_log_entry(data)
    assert review.reviewText == "A readable translation."
    assert review.to_film_summary().lid == "FilmLid"
    assert review.film is None
