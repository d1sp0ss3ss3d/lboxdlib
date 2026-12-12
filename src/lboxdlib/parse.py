"""Public HTML parsing facade, including the activity record types it returns.

For offline activity parsing, pass ``hydrate_likes=False`` to avoid network
enrichment. The parser implementations remain in ``lboxdlib.parsers``.
"""

from lboxdlib.parsers import (
    ActivityActor,
    ActivitySummary,
    ReferencedUser,
    extract_activity,
    extract_activity_items,
    extract_comments,
    extract_diary,
    extract_films,
    extract_lids,
    extract_member_summaries,
    extract_reviews,
    extract_tags,
    extract_user_slugs,
    extract_users,
    member_summary_from_dom,
    slugs_for_pronouns,
)
from lboxdlib.parsers.activity import DiaryActivity, ReviewActivity, ReviewReferenceActivity
from lboxdlib.parsers.lists import extract_list, extract_lists
from lboxdlib.parsers.review_details import review_from_log_entry

__all__ = [
    "review_from_log_entry",

    "extract_list",
    "extract_lists",

    "ActivityActor",
    "ActivitySummary",
    "ReferencedUser",
    "DiaryActivity",
    "ReviewActivity",
    "ReviewReferenceActivity",
    "extract_activity",
    "extract_activity_items",
    "extract_comments",
    "extract_diary",
    "extract_films",
    "extract_lids",
    "extract_member_summaries",
    "extract_reviews",
    "extract_tags",
    "extract_user_slugs",
    "extract_users",
    "member_summary_from_dom",
    "slugs_for_pronouns",
]
