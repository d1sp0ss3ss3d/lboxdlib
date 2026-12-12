from lboxdlib.fetchers.activity import activity_filter_params


def test_diary_review_activity_filter_preset_is_present():
    assert activity_filter_params(preset="diary_reviews") == (
        ("diaryEntries", "true"), ("reviews", "true"),
    )
