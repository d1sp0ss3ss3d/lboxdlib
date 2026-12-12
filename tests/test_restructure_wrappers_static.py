from pathlib import Path
from importlib import import_module


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src" / "lboxdlib"


EXPECTED_WRAPPERS = [
    "models/typedefs.py",
    "parsers/activity.py",
    "parsers/reviews.py",
    "parsers/films.py",
    "parsers/users.py",
    "fetchers/activity.py",
    "fetchers/reviews.py",
    "fetchers/users.py",
    "actions/likes.py",
    "actions/follows.py",
    "selectors/rated_viewings.py",
    "workflows/batch_like_reviews.py",
    "workflows/reciprocal_follow_cleanup.py",
]


def test_public_restructure_wrapper_files_exist():
    missing = [path for path in EXPECTED_WRAPPERS if not (SRC / path).exists()]
    assert missing == []


def test_facades_delegate_to_the_current_implementations():
    for facade, implementation, name in [
        ("select", "selectors.rated_viewings", "select_rated_viewings"),
        ("parse", "parsers.activity", "extract_activity"),
        ("fetch", "fetchers.reviews", "fetch_reviews"),
    ]:
        public = getattr(import_module(f"lboxdlib.{facade}"), name)
        canonical = getattr(import_module(f"lboxdlib.{implementation}"), name)
        assert public is canonical
