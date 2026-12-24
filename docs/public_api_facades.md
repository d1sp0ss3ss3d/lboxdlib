# Public API facade plan

The user-facing API is intentionally smaller than the internal package tree.
Callers should generally import common stable objects directly from `lboxdlib`,
or use grouped facade modules when they want a clearer namespace.

## Package-root imports

```python
from lboxdlib import FilmHydrator, ListManager, hydrate_lids
from lboxdlib import fetch_reviews, fetch_users, select_rated_viewings
from lboxdlib import like_review, unfollow_user, batch_unfollow_users
from lboxdlib import user_follows, resolve_user_slug
```

## Stable facade imports

### Authentication/session

```python
from lboxdlib.auth import ensure_session

session = ensure_session(auto=False)
username = session.signed_in_user
csrf = session.csrf
```

### Fetching

```python
from lboxdlib.fetch import fetch_films, fetch_reviews, fetch_users, fetch_activity
from lboxdlib.fetch import fetch_review_and_diary_activity
```

### Parsing

```python
from lboxdlib.parse import extract_activity, extract_reviews, extract_users, extract_films
from lboxdlib.parse import ReviewActivity, DiaryActivity, ReviewReferenceActivity
```

### Selection/discovery

```python
from lboxdlib.select import select_rated_viewings, select_rating_range
from lboxdlib.select import find_recent_highly_rated_by_friends
```

### Authenticated actions

```python
from lboxdlib.actions import like_review, unlike_review
from lboxdlib.actions import follow_user, unfollow_user, batch_unfollow_users
from lboxdlib.actions import set_watchlist, set_watched
```

### Lists and film hydration

```python
from lboxdlib.lists import FilmHydrator, ListManager, hydrate_lids
from lboxdlib.lists import DEFAULT_GENERATOR_LIST_SLUG, DEFAULT_MAX_BATCH_SIZE
```

### Relationships

```python
from lboxdlib.relationships import user_follows, resolve_user_slug
```

### Models/results

```python
from lboxdlib import UserSummary, ReviewSummary, DiaryEntry
from lboxdlib.select import RatedViewingSelection
from lboxdlib.parse import ReviewActivity, DiaryActivity
```

## Scripts versus library API

Opinionated account-maintenance workflows should live in top-level `scripts/`
rather than being taught as core public API:

```text
scripts/batch_like_reviews.py
scripts/unfollow_nonfollowers.py
scripts/scrape_films.py
```

The reusable building blocks used by those scripts remain public facades.

## Rule of thumb

- Use `fetch` for read-only network retrieval.
- Use `parse` when you already have HTML.
- Use `select` when you want filtered/discovered read-only results.
- Use `actions` for authenticated write operations on explicit targets.
- Use `lists` for list management and film hydration.
- Use `relationships` for read-only follow/follower predicates.
- Use `scripts/` for opinionated policy automations.
- Use deeper modules only when extending the library internals.


## Public session object

`LBoxdSession` is a first-class public API object exposed from both `lboxdlib` and `lboxdlib.auth`. It wraps the underlying curl-cffi session, delegates HTTP methods such as `.get()` and `.post()`, accepts either an existing cookie JSON file or supplied cookies, and exposes `.username` / `.signed_in_user` plus `.csrf` convenience properties. Prefer those properties. `get_csrf` and `get_signed_in_user` are deprecated for wrapper callers and retained for raw-session compatibility without runtime warnings.

The `fetch`, `parse`, and `select` facades re-export the current `fetchers`,
`parsers`, and `selectors` objects without wrapping them. Both import styles
remain available. `parse` also exposes `ReviewActivity`, `DiaryActivity`, and
`ReviewReferenceActivity`. For offline activity parsing, explicitly pass
`hydrate_likes=False`.

```python
from pathlib import Path
from lboxdlib import LBoxdSession

session = LBoxdSession(
    json_path=Path("~/.lb_session.json").expanduser(),
    cookies=cookies,
)
```


## List browsing and search pages

The CLI-oriented read APIs are additive. `fetch_list(session, url, pages=1)`
returns `ListDetails` with title, owner, HTML/text description, ranked state and
ordered `ListEntry` records. Each entry retains its zero-based source position,
partial `FilmSummary`, and HTML/text notes. `pages=None` exhausts the list;
`next_url` identifies a bounded read's continuation. Repeated films remain
separate list occurrences.

`fetch_list` reads detail pages, which carry notes. When Letterboxd refuses one
(`ACCESS_DENIED`), it moves to the ordinary grid pages without retrying the
refused page. Grid pages have the same entries and positions but no notes, so
check `notes_available` on the result or an entry before treating `notes=None` as
"no note". If a grid page does not line up with detail pages already read, the
list is reread from the grid; a read that started on a later detail page raises
`ACCESS_DENIED` instead. A `next_url` for a later grid page stays on the grid.
Continuing from a later detail page that is refused on the first request assumes
both page kinds hold the same number of entries; check that the first position
follows the last one you have. Rate limits and sign-in errors always raise.

`fetch_lists` returns a `SearchPage` of `ListSummary`
records from member list pages. These read models are separate from `ListRecord`
and list-command payloads. Fetch and parser operations are also exported through
`lboxdlib.fetch` and `lboxdlib.parse`.

`SearchManager.search_lists`, `.search_members` and `.search_reviews` return typed
`SearchPage` records with `items`, `next_cursor`, `has_more` and `pages_fetched`.
They accept `pages=1`, optional `cursor`, and `adult=True`. Queries are encoded as
a single search path component; pagination uses the existing search AJAX helper.
`search_films` continues to use autocomplete and returns `AutocompleteFilm` objects.

`fetch_friend_reviews(session, film_url=None, pages=1, cursor=None,
next_url=None, full_reviews=False)` returns a review `SearchPage`. Recent results
come from authored review activity with like hydration disabled. Film-specific
reads discover the friend-review CSI fragment from the film page and retain its
full-list continuation. `full_reviews=True` uses the existing review-detail
hydration, preserving `isFullReview=False` when details are unavailable.

New read operations reject sign-in redirects, browser challenges and rate limits
as errors rather than returning empty results. Anonymous search primes its
isolated session before reading the CSRF cookie.


## Interactive account integration and preferred-language reviews

`ListManager.get_all_lists()` remains the one-request personal-list enumeration.
Its two lists contain raw records with `link`, `numEntries`, `boxdItCode` and
numeric `id`; `ListSummary.from_manager_record(record, owner=...)` adapts them.
These are distinct from `fetch_lists` public-page results. Invalid personal-list
responses raise an error instead of masquerading as an empty account.

`ensure_session(..., force_login=True)` explicitly renews/replaces a saved login
through the existing credential path. Default cookie precedence is unchanged.
Unattended renewal requires a complete credential pair; an authenticated wrapper's
`set_anonymous` can switch routing without discarding that stored identity.

`fetch_review_details(session, review_or_short_id, preferred_language="en-US")`
uses GET `/api/v0/log-entry/{id}` with a normalized preferred-language query. It
adapts `review.text` as selected-language HTML and retains original `review.lbml`,
language codes and translation provider in `ReviewSummary`. It preserves numeric
viewing IDs separately from short log-entry IDs. Existing `fetch_reviews` and
`fetch_friend_reviews` accept `preferred_language` for explicit full-review
hydration; their default listing behavior remains unchanged.
