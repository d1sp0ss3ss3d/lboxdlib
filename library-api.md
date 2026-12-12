## `lboxdlib`

lboxdlib public API.

Common operations are available directly from the package root while their
implementations remain in domain-specific modules. Root exports are lazy so
``import lboxdlib`` stays lightweight.

**Modules:**

- [**actions**](#lboxdlib.actions) – Authenticated write actions against Letterboxd.
- [**auth**](#lboxdlib.auth) – Core Letterboxd session management using curl_cffi.
- [**fetchers**](#lboxdlib.fetchers) – Network fetch helpers grouped by Letterboxd resource type.
- [**lists**](#lboxdlib.lists) – Stable public list and film-hydration API.
- [**models**](#lboxdlib.models) – Domain/result models used throughout lboxdlib.
- [**parsers**](#lboxdlib.parsers) – HTML parsers for Letterboxd pages and fragments.
- [**pronouns**](#lboxdlib.pronouns) – Pronoun normalization and conservative Letterboxd activity inference.
- [**relationships**](#lboxdlib.relationships) – Session-backed relationship checks for Letterboxd users.
- [**search**](#lboxdlib.search) – Letterboxd Search Management Module
- [**selectors**](#lboxdlib.selectors) – Read-only selection, filtering, and URL transformation helpers.
- [**workflows**](#lboxdlib.workflows) – Multi-step workflows built from lboxdlib fetchers, selectors, and actions.

### `lboxdlib.actions`

Authenticated write actions against Letterboxd.

**Modules:**

- [**comments**](#lboxdlib.actions.comments) – Authenticated Letterboxd review-comment mutations.
- [**customize**](#lboxdlib.actions.customize) – 
- [**diary**](#lboxdlib.actions.diary) – Letterboxd diary entry helpers.
- [**follows**](#lboxdlib.actions.follows) – Letterboxd follow and unfollow requests.
- [**likes**](#lboxdlib.actions.likes) – Letterboxd like-state helpers for review/diary viewings.
- [**ratings**](#lboxdlib.actions.ratings) – 
- [**settings**](#lboxdlib.actions.settings) – 
- [**watch**](#lboxdlib.actions.watch) – 

**Classes:**

- [**ChangePasswordError**](#lboxdlib.actions.ChangePasswordError) – 
- [**ChangePasswordResult**](#lboxdlib.actions.ChangePasswordResult) – 
- [**DiaryEntryResult**](#lboxdlib.actions.DiaryEntryResult) – Result wrapper for created/updated diary entries.
- [**ExportUserDataResult**](#lboxdlib.actions.ExportUserDataResult) – 
- [**FollowFailure**](#lboxdlib.actions.FollowFailure) – 
- [**FollowResult**](#lboxdlib.actions.FollowResult) – 
- [**FollowableUser**](#lboxdlib.actions.FollowableUser) – 
- [**LetterboxdCSRFError**](#lboxdlib.actions.LetterboxdCSRFError) – 
- [**LetterboxdMediaError**](#lboxdlib.actions.LetterboxdMediaError) – 
- [**LikeStateResult**](#lboxdlib.actions.LikeStateResult) – Normalized result from setting a review/viewing like state.
- [**MediaChoice**](#lboxdlib.actions.MediaChoice) – 
- [**MediaPicker**](#lboxdlib.actions.MediaPicker) – Parsed poster/backdrop picker.
- [**PosteritatiResolvedImage**](#lboxdlib.actions.PosteritatiResolvedImage) – 
- [**ReviewLikeStateHydrationError**](#lboxdlib.actions.ReviewLikeStateHydrationError) – Raised when Letterboxd review liked-state metadata is invalid.
- [**UpdateProfileError**](#lboxdlib.actions.UpdateProfileError) – 
- [**UpdateProfileResult**](#lboxdlib.actions.UpdateProfileResult) – 

**Functions:**

- [**add_to_watchlist**](#lboxdlib.actions.add_to_watchlist) – Add a film to the user's watchlist.
- [**build_create_diary_payload**](#lboxdlib.actions.build_create_diary_payload) – Build the proven CREATE payload.
- [**build_update_diary_payload**](#lboxdlib.actions.build_update_diary_payload) – Build the proven UPDATE payload.
- [**change_password**](#lboxdlib.actions.change_password) – Change the password for the authenticated Letterboxd account.
- [**choose_last_media**](#lboxdlib.actions.choose_last_media) – Convenience method for tests:
- [**customize_backdrop**](#lboxdlib.actions.customize_backdrop) – Convenience wrapper:
- [**customize_media**](#lboxdlib.actions.customize_media) – Submit a poster/backdrop choice to Letterboxd.
- [**customize_poster**](#lboxdlib.actions.customize_poster) – Convenience wrapper:
- [**delete_comment**](#lboxdlib.actions.delete_comment) – Delete an existing Letterboxd review comment.
- [**delete_diary_entry**](#lboxdlib.actions.delete_diary_entry) – Delete a Letterboxd diary/review entry.
- [**edit_comment**](#lboxdlib.actions.edit_comment) – Replace the text of an existing Letterboxd review comment.
- [**export_user_data**](#lboxdlib.actions.export_user_data) – Download the authenticated user's Letterboxd data export ZIP.
- [**follow_user**](#lboxdlib.actions.follow_user) – Follow one member.
- [**follow_users**](#lboxdlib.actions.follow_users) – Apply a state to multiple members, collecting results and exceptions.
- [**get_media_picker**](#lboxdlib.actions.get_media_picker) – 
- [**get_metadata**](#lboxdlib.actions.get_metadata) – Batch fetch watched + watchlisted state.
- [**get_review_like_states**](#lboxdlib.actions.get_review_like_states) – Return the signed-in viewer's current like state for review viewings.
- [**get_watched_status**](#lboxdlib.actions.get_watched_status) – Batch watched-only convenience wrapper.
- [**get_watchlist_status**](#lboxdlib.actions.get_watchlist_status) – Batch watchlist-only convenience wrapper.
- [**like_review**](#lboxdlib.actions.like_review) – Like a review, promoting a reported rate limit to ``RateLimitError``.
- [**post_comment**](#lboxdlib.actions.post_comment) – Post a comment to a Letterboxd review/viewing.
- [**rate_by_lid**](#lboxdlib.actions.rate_by_lid) – PATCH Letterboxd ratings for a list of Letterboxd film lids.
- [**remove_from_watchlist**](#lboxdlib.actions.remove_from_watchlist) – Remove a film from the user's watchlist.
- [**resolve_followable_user**](#lboxdlib.actions.resolve_followable_user) – Get the slug and profile URL from a string or user-like object.
- [**resolve_posteritati_image**](#lboxdlib.actions.resolve_posteritati_image) – Resolve a Letterboxd Posteritati posterId to the actual Posteritati CDN image.
- [**save_diary_entry**](#lboxdlib.actions.save_diary_entry) – Create a Letterboxd diary entry.
- [**set_following**](#lboxdlib.actions.set_following) – Request a follow state and return Letterboxd's response as a FollowResult.
- [**set_review_like_state**](#lboxdlib.actions.set_review_like_state) – Set the like state for a Letterboxd review/diary viewing.
- [**set_watched**](#lboxdlib.actions.set_watched) – POST /s/film:{id}/watch/
- [**set_watchlist**](#lboxdlib.actions.set_watchlist) – Set a film's watchlist state.
- [**summarize_choices**](#lboxdlib.actions.summarize_choices) – Display-independent summary for logging/testing.
- [**toggle_watched**](#lboxdlib.actions.toggle_watched) – Toggle watched state by first reading current metadata.
- [**toggle_watchlist**](#lboxdlib.actions.toggle_watchlist) – Toggle watchlist state by first reading current metadata.
- [**unfollow_user**](#lboxdlib.actions.unfollow_user) – Unfollow one member.
- [**unfollow_users**](#lboxdlib.actions.unfollow_users) – Unfollow an explicit list of members.
- [**unlike_review**](#lboxdlib.actions.unlike_review) – Unlike a Letterboxd review/diary viewing.
- [**update_bio**](#lboxdlib.actions.update_bio) – Update the authenticated user's Letterboxd bio.
- [**update_diary_entry**](#lboxdlib.actions.update_diary_entry) – Update an existing Letterboxd diary entry.

**Attributes:**

- [**batch_follow_users**](#lboxdlib.actions.batch_follow_users) – 
- [**batch_unfollow_users**](#lboxdlib.actions.batch_unfollow_users) – 

#### `lboxdlib.actions.ChangePasswordError`

```python
ChangePasswordError(result)
```

Bases: <code>[RuntimeError](#RuntimeError)</code>

**Attributes:**

- [**result**](#lboxdlib.actions.ChangePasswordError.result) – 

##### `lboxdlib.actions.ChangePasswordError.result`

```python
result = result
```

#### `lboxdlib.actions.ChangePasswordResult`

```python
ChangePasswordResult(result, csrf, messages, error_codes, error_fields, raw)
```

**Functions:**

- [**from_payload**](#lboxdlib.actions.ChangePasswordResult.from_payload) – 

**Attributes:**

- [**csrf**](#lboxdlib.actions.ChangePasswordResult.csrf) (<code>[str](#str) | None</code>) – 
- [**error_codes**](#lboxdlib.actions.ChangePasswordResult.error_codes) (<code>[tuple](#tuple)[[str](#str), ...]</code>) – 
- [**error_fields**](#lboxdlib.actions.ChangePasswordResult.error_fields) (<code>[tuple](#tuple)[[str](#str), ...]</code>) – 
- [**messages**](#lboxdlib.actions.ChangePasswordResult.messages) (<code>[tuple](#tuple)[[str](#str), ...]</code>) – 
- [**ok**](#lboxdlib.actions.ChangePasswordResult.ok) (<code>[bool](#bool)</code>) – 
- [**raw**](#lboxdlib.actions.ChangePasswordResult.raw) (<code>[dict](#dict)[[str](#str), [Any](#typing.Any)]</code>) – 
- [**result**](#lboxdlib.actions.ChangePasswordResult.result) (<code>[bool](#bool)</code>) – 

##### `lboxdlib.actions.ChangePasswordResult.csrf`

```python
csrf: str | None
```

##### `lboxdlib.actions.ChangePasswordResult.error_codes`

```python
error_codes: tuple[str, ...]
```

##### `lboxdlib.actions.ChangePasswordResult.error_fields`

```python
error_fields: tuple[str, ...]
```

##### `lboxdlib.actions.ChangePasswordResult.from_payload`

```python
from_payload(payload)
```

##### `lboxdlib.actions.ChangePasswordResult.messages`

```python
messages: tuple[str, ...]
```

##### `lboxdlib.actions.ChangePasswordResult.ok`

```python
ok: bool
```

##### `lboxdlib.actions.ChangePasswordResult.raw`

```python
raw: dict[str, Any]
```

##### `lboxdlib.actions.ChangePasswordResult.result`

```python
result: bool
```

#### `lboxdlib.actions.DiaryEntryResult`

```python
DiaryEntryResult(entry_id, url, payload, response, viewing_id=None)
```

Result wrapper for created/updated diary entries.

<details class="entry_id" open markdown="1">
<summary>entry_id</summary>

Short API log-entry id returned as ``response["logEntry"]["id"]``.
Used by PATCH /api/v0/production-log-entry/{entry_id}.

</details>

<details class="viewing_id" open markdown="1">
<summary>viewing_id</summary>

Numeric legacy/internal viewing id.
Used by POST /s/viewing:{viewing_id}/delete.
Usually extracted lazily from the public review URL.

</details>

**Attributes:**

- [**entry_id**](#lboxdlib.actions.DiaryEntryResult.entry_id) (<code>[str](#str)</code>) – 
- [**payload**](#lboxdlib.actions.DiaryEntryResult.payload) (<code>[dict](#dict)[[str](#str), [Any](#typing.Any)]</code>) – 
- [**response**](#lboxdlib.actions.DiaryEntryResult.response) (<code>[dict](#dict)[[str](#str), [Any](#typing.Any)]</code>) – 
- [**url**](#lboxdlib.actions.DiaryEntryResult.url) (<code>[str](#str) | None</code>) – 
- [**viewing_id**](#lboxdlib.actions.DiaryEntryResult.viewing_id) (<code>[int](#int) | None</code>) – 

##### `lboxdlib.actions.DiaryEntryResult.entry_id`

```python
entry_id: str
```

##### `lboxdlib.actions.DiaryEntryResult.payload`

```python
payload: dict[str, Any]
```

##### `lboxdlib.actions.DiaryEntryResult.response`

```python
response: dict[str, Any]
```

##### `lboxdlib.actions.DiaryEntryResult.url`

```python
url: str | None
```

##### `lboxdlib.actions.DiaryEntryResult.viewing_id`

```python
viewing_id: int | None = None
```

#### `lboxdlib.actions.ExportUserDataResult`

```python
ExportUserDataResult(path, filename, size_bytes, content_type)
```

**Attributes:**

- [**content_type**](#lboxdlib.actions.ExportUserDataResult.content_type) (<code>[str](#str)</code>) – 
- [**filename**](#lboxdlib.actions.ExportUserDataResult.filename) (<code>[str](#str)</code>) – 
- [**path**](#lboxdlib.actions.ExportUserDataResult.path) (<code>[Path](#pathlib.Path)</code>) – 
- [**size_bytes**](#lboxdlib.actions.ExportUserDataResult.size_bytes) (<code>[int](#int)</code>) – 

##### `lboxdlib.actions.ExportUserDataResult.content_type`

```python
content_type: str
```

##### `lboxdlib.actions.ExportUserDataResult.filename`

```python
filename: str
```

##### `lboxdlib.actions.ExportUserDataResult.path`

```python
path: Path
```

##### `lboxdlib.actions.ExportUserDataResult.size_bytes`

```python
size_bytes: int
```

#### `lboxdlib.actions.FollowFailure`

```python
FollowFailure(member_slug, action, error, target=None)
```

**Attributes:**

- [**action**](#lboxdlib.actions.FollowFailure.action) (<code>[FollowAction](#lboxdlib.actions.follows.FollowAction)</code>) – 
- [**error**](#lboxdlib.actions.FollowFailure.error) (<code>[str](#str)</code>) – 
- [**member_slug**](#lboxdlib.actions.FollowFailure.member_slug) (<code>[str](#str) | None</code>) – 
- [**target**](#lboxdlib.actions.FollowFailure.target) (<code>[str](#str) | None</code>) – 

##### `lboxdlib.actions.FollowFailure.action`

```python
action: FollowAction
```

##### `lboxdlib.actions.FollowFailure.error`

```python
error: str
```

##### `lboxdlib.actions.FollowFailure.member_slug`

```python
member_slug: str | None
```

##### `lboxdlib.actions.FollowFailure.target`

```python
target: str | None = None
```

#### `lboxdlib.actions.FollowResult`

```python
FollowResult(member_slug, action, changed, desired_state, following, message=None, error_codes=list(), error_fields=list(), csrf=None, raw=None)
```

**Attributes:**

- [**action**](#lboxdlib.actions.FollowResult.action) (<code>[FollowAction](#lboxdlib.actions.follows.FollowAction)</code>) – 
- [**changed**](#lboxdlib.actions.FollowResult.changed) (<code>[bool](#bool)</code>) – 
- [**csrf**](#lboxdlib.actions.FollowResult.csrf) (<code>[str](#str) | None</code>) – 
- [**desired_state**](#lboxdlib.actions.FollowResult.desired_state) (<code>[bool](#bool)</code>) – 
- [**error_codes**](#lboxdlib.actions.FollowResult.error_codes) (<code>[list](#list)[[str](#str)]</code>) – 
- [**error_fields**](#lboxdlib.actions.FollowResult.error_fields) (<code>[list](#list)[[str](#str)]</code>) – 
- [**following**](#lboxdlib.actions.FollowResult.following) (<code>[bool](#bool)</code>) – 
- [**member_slug**](#lboxdlib.actions.FollowResult.member_slug) (<code>[str](#str)</code>) – 
- [**message**](#lboxdlib.actions.FollowResult.message) (<code>[str](#str) | None</code>) – 
- [**raw**](#lboxdlib.actions.FollowResult.raw) (<code>[dict](#dict)[[str](#str), [Any](#typing.Any)] | None</code>) – 

##### `lboxdlib.actions.FollowResult.action`

```python
action: FollowAction
```

##### `lboxdlib.actions.FollowResult.changed`

```python
changed: bool
```

##### `lboxdlib.actions.FollowResult.csrf`

```python
csrf: str | None = None
```

##### `lboxdlib.actions.FollowResult.desired_state`

```python
desired_state: bool
```

##### `lboxdlib.actions.FollowResult.error_codes`

```python
error_codes: list[str] = field(default_factory=list)
```

##### `lboxdlib.actions.FollowResult.error_fields`

```python
error_fields: list[str] = field(default_factory=list)
```

##### `lboxdlib.actions.FollowResult.following`

```python
following: bool
```

##### `lboxdlib.actions.FollowResult.member_slug`

```python
member_slug: str
```

##### `lboxdlib.actions.FollowResult.message`

```python
message: str | None = None
```

##### `lboxdlib.actions.FollowResult.raw`

```python
raw: dict[str, Any] | None = None
```

#### `lboxdlib.actions.FollowableUser`

```python
FollowableUser(slug, url)
```

**Attributes:**

- [**slug**](#lboxdlib.actions.FollowableUser.slug) (<code>[str](#str)</code>) – 
- [**url**](#lboxdlib.actions.FollowableUser.url) (<code>[str](#str)</code>) – 

##### `lboxdlib.actions.FollowableUser.slug`

```python
slug: str
```

##### `lboxdlib.actions.FollowableUser.url`

```python
url: str
```

#### `lboxdlib.actions.LetterboxdCSRFError`

Bases: <code>[LetterboxdMediaError](#lboxdlib.actions.customize.LetterboxdMediaError)</code>

#### `lboxdlib.actions.LetterboxdMediaError`

Bases: <code>[RuntimeError](#RuntimeError)</code>

#### `lboxdlib.actions.LikeStateResult`

```python
LikeStateResult(result, liked, count, likeable_type, likeable_id, boxd_it_code, response, attempted=True, changed=None, reason=None, rating=None)
```

Normalized result from setting a review/viewing like state.

**Attributes:**

- [**attempted**](#lboxdlib.actions.LikeStateResult.attempted) (<code>[bool](#bool)</code>) – 
- [**boxd_it_code**](#lboxdlib.actions.LikeStateResult.boxd_it_code) (<code>[str](#str) | None</code>) – 
- [**changed**](#lboxdlib.actions.LikeStateResult.changed) (<code>[bool](#bool) | None</code>) – 
- [**count**](#lboxdlib.actions.LikeStateResult.count) (<code>[int](#int) | None</code>) – 
- [**likeable_id**](#lboxdlib.actions.LikeStateResult.likeable_id) (<code>[int](#int) | None</code>) – 
- [**likeable_type**](#lboxdlib.actions.LikeStateResult.likeable_type) (<code>[str](#str) | None</code>) – 
- [**liked**](#lboxdlib.actions.LikeStateResult.liked) (<code>[bool](#bool)</code>) – 
- [**rating**](#lboxdlib.actions.LikeStateResult.rating) (<code>[float](#float) | None</code>) – 
- [**reason**](#lboxdlib.actions.LikeStateResult.reason) (<code>[str](#str) | None</code>) – 
- [**response**](#lboxdlib.actions.LikeStateResult.response) (<code>[dict](#dict)[[str](#str), [Any](#typing.Any)]</code>) – 
- [**result**](#lboxdlib.actions.LikeStateResult.result) (<code>[bool](#bool)</code>) – 

##### `lboxdlib.actions.LikeStateResult.attempted`

```python
attempted: bool = True
```

##### `lboxdlib.actions.LikeStateResult.boxd_it_code`

```python
boxd_it_code: str | None
```

##### `lboxdlib.actions.LikeStateResult.changed`

```python
changed: bool | None = None
```

##### `lboxdlib.actions.LikeStateResult.count`

```python
count: int | None
```

##### `lboxdlib.actions.LikeStateResult.likeable_id`

```python
likeable_id: int | None
```

##### `lboxdlib.actions.LikeStateResult.likeable_type`

```python
likeable_type: str | None
```

##### `lboxdlib.actions.LikeStateResult.liked`

```python
liked: bool
```

##### `lboxdlib.actions.LikeStateResult.rating`

```python
rating: float | None = None
```

##### `lboxdlib.actions.LikeStateResult.reason`

```python
reason: str | None = None
```

##### `lboxdlib.actions.LikeStateResult.response`

```python
response: dict[str, Any]
```

##### `lboxdlib.actions.LikeStateResult.result`

```python
result: bool
```

#### `lboxdlib.actions.MediaChoice`

```python
MediaChoice(media_id, source, media_type, lang=None, aspect_ratio=None, popularity=None, preview_url=None, film_numeric_id=None, film_slug=None, is_default=False, is_selected=False, is_global_selected=False)
```

**Functions:**

- [**best_image_url**](#lboxdlib.actions.MediaChoice.best_image_url) – Best usable image URL.
- [**generated_letterboxd_preview_url**](#lboxdlib.actions.MediaChoice.generated_letterboxd_preview_url) – 
- [**posteritati_page_url**](#lboxdlib.actions.MediaChoice.posteritati_page_url) – 
- [**resolve_posteritati_image_url**](#lboxdlib.actions.MediaChoice.resolve_posteritati_image_url) – 
- [**source_image_url**](#lboxdlib.actions.MediaChoice.source_image_url) – Direct-ish source image URL.
- [**tmdb_url**](#lboxdlib.actions.MediaChoice.tmdb_url) – 

**Attributes:**

- [**aspect_ratio**](#lboxdlib.actions.MediaChoice.aspect_ratio) (<code>[Optional](#typing.Optional)[[float](#float)]</code>) – 
- [**film_numeric_id**](#lboxdlib.actions.MediaChoice.film_numeric_id) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**film_slug**](#lboxdlib.actions.MediaChoice.film_slug) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**is_default**](#lboxdlib.actions.MediaChoice.is_default) (<code>[bool](#bool)</code>) – 
- [**is_global_selected**](#lboxdlib.actions.MediaChoice.is_global_selected) (<code>[bool](#bool)</code>) – 
- [**is_selected**](#lboxdlib.actions.MediaChoice.is_selected) (<code>[bool](#bool)</code>) – 
- [**lang**](#lboxdlib.actions.MediaChoice.lang) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**media_id**](#lboxdlib.actions.MediaChoice.media_id) (<code>[str](#str)</code>) – 
- [**media_type**](#lboxdlib.actions.MediaChoice.media_type) (<code>[MediaType](#lboxdlib.actions.customize.MediaType)</code>) – 
- [**popularity**](#lboxdlib.actions.MediaChoice.popularity) (<code>[Optional](#typing.Optional)[[int](#int)]</code>) – 
- [**preview_url**](#lboxdlib.actions.MediaChoice.preview_url) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**source**](#lboxdlib.actions.MediaChoice.source) (<code>[str](#str)</code>) – 

##### `lboxdlib.actions.MediaChoice.aspect_ratio`

```python
aspect_ratio: Optional[float] = None
```

##### `lboxdlib.actions.MediaChoice.best_image_url`

```python
best_image_url(*, session=None)
```

Best usable image URL.

<details class="preference-order" open markdown="1">
<summary>Preference order</summary>

1. Letterboxd picker preview URL
2. Reconstructed Letterboxd resized URL
3. TMDB direct URL / Posteritati CDN URL if session is provided

</details>

##### `lboxdlib.actions.MediaChoice.film_numeric_id`

```python
film_numeric_id: Optional[str] = None
```

##### `lboxdlib.actions.MediaChoice.film_slug`

```python
film_slug: Optional[str] = None
```

##### `lboxdlib.actions.MediaChoice.generated_letterboxd_preview_url`

```python
generated_letterboxd_preview_url()
```

##### `lboxdlib.actions.MediaChoice.is_default`

```python
is_default: bool = False
```

##### `lboxdlib.actions.MediaChoice.is_global_selected`

```python
is_global_selected: bool = False
```

##### `lboxdlib.actions.MediaChoice.is_selected`

```python
is_selected: bool = False
```

##### `lboxdlib.actions.MediaChoice.lang`

```python
lang: Optional[str] = None
```

##### `lboxdlib.actions.MediaChoice.media_id`

```python
media_id: str
```

##### `lboxdlib.actions.MediaChoice.media_type`

```python
media_type: MediaType
```

##### `lboxdlib.actions.MediaChoice.popularity`

```python
popularity: Optional[int] = None
```

##### `lboxdlib.actions.MediaChoice.posteritati_page_url`

```python
posteritati_page_url()
```

##### `lboxdlib.actions.MediaChoice.preview_url`

```python
preview_url: Optional[str] = None
```

##### `lboxdlib.actions.MediaChoice.resolve_posteritati_image_url`

```python
resolve_posteritati_image_url(session)
```

##### `lboxdlib.actions.MediaChoice.source`

```python
source: str
```

##### `lboxdlib.actions.MediaChoice.source_image_url`

```python
source_image_url(*, session=None)
```

Direct-ish source image URL.

<details class="tmdb" open markdown="1">
<summary>TMDB</summary>

Generated directly.

</details>

<details class="posteritati" open markdown="1">
<summary>Posteritati</summary>

Requires fetching the Posteritati page, because posterId maps to
the Posteritati page, not directly to the CDN image path.

</details>

##### `lboxdlib.actions.MediaChoice.tmdb_url`

```python
tmdb_url(*, poster_size='w500', backdrop_size='w780')
```

#### `lboxdlib.actions.MediaPicker`

```python
MediaPicker(film_slug, media_type, action, action_url, default_media_item_id, selected_media_item_id, global_selected_media_item_id, default_object_only_selection, object_id='', film_numeric_id=None, choices=None)
```

Parsed poster/backdrop picker.

**Functions:**

- [**get_choice**](#lboxdlib.actions.MediaPicker.get_choice) – 

**Attributes:**

- [**action**](#lboxdlib.actions.MediaPicker.action) (<code>[str](#str)</code>) – 
- [**action_url**](#lboxdlib.actions.MediaPicker.action_url) (<code>[str](#str)</code>) – 
- [**choices**](#lboxdlib.actions.MediaPicker.choices) (<code>[list](#list)[[MediaChoice](#lboxdlib.actions.customize.MediaChoice)] | None</code>) – 
- [**default_media_item_id**](#lboxdlib.actions.MediaPicker.default_media_item_id) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**default_object_only_selection**](#lboxdlib.actions.MediaPicker.default_object_only_selection) (<code>[bool](#bool)</code>) – 
- [**film_numeric_id**](#lboxdlib.actions.MediaPicker.film_numeric_id) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**film_slug**](#lboxdlib.actions.MediaPicker.film_slug) (<code>[str](#str)</code>) – 
- [**global_selected_media_item_id**](#lboxdlib.actions.MediaPicker.global_selected_media_item_id) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**last_choice**](#lboxdlib.actions.MediaPicker.last_choice) (<code>[MediaChoice](#lboxdlib.actions.customize.MediaChoice)</code>) – 
- [**media_type**](#lboxdlib.actions.MediaPicker.media_type) (<code>[MediaType](#lboxdlib.actions.customize.MediaType)</code>) – 
- [**object_id**](#lboxdlib.actions.MediaPicker.object_id) (<code>[str](#str)</code>) – 
- [**selected_choice**](#lboxdlib.actions.MediaPicker.selected_choice) (<code>[Optional](#typing.Optional)[[MediaChoice](#lboxdlib.actions.customize.MediaChoice)]</code>) – 
- [**selected_media_item_id**](#lboxdlib.actions.MediaPicker.selected_media_item_id) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 

##### `lboxdlib.actions.MediaPicker.action`

```python
action: str
```

##### `lboxdlib.actions.MediaPicker.action_url`

```python
action_url: str
```

##### `lboxdlib.actions.MediaPicker.choices`

```python
choices: list[MediaChoice] | None = None
```

##### `lboxdlib.actions.MediaPicker.default_media_item_id`

```python
default_media_item_id: Optional[str]
```

##### `lboxdlib.actions.MediaPicker.default_object_only_selection`

```python
default_object_only_selection: bool
```

##### `lboxdlib.actions.MediaPicker.film_numeric_id`

```python
film_numeric_id: Optional[str] = None
```

##### `lboxdlib.actions.MediaPicker.film_slug`

```python
film_slug: str
```

##### `lboxdlib.actions.MediaPicker.get_choice`

```python
get_choice(media_id, *, source=None)
```

##### `lboxdlib.actions.MediaPicker.global_selected_media_item_id`

```python
global_selected_media_item_id: Optional[str]
```

##### `lboxdlib.actions.MediaPicker.last_choice`

```python
last_choice: MediaChoice
```

##### `lboxdlib.actions.MediaPicker.media_type`

```python
media_type: MediaType
```

##### `lboxdlib.actions.MediaPicker.object_id`

```python
object_id: str = ''
```

##### `lboxdlib.actions.MediaPicker.selected_choice`

```python
selected_choice: Optional[MediaChoice]
```

##### `lboxdlib.actions.MediaPicker.selected_media_item_id`

```python
selected_media_item_id: Optional[str]
```

#### `lboxdlib.actions.PosteritatiResolvedImage`

```python
PosteritatiResolvedImage(poster_id, page_url, canonical_url, image_url, title=None)
```

**Attributes:**

- [**canonical_url**](#lboxdlib.actions.PosteritatiResolvedImage.canonical_url) (<code>[str](#str)</code>) – 
- [**image_url**](#lboxdlib.actions.PosteritatiResolvedImage.image_url) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**page_url**](#lboxdlib.actions.PosteritatiResolvedImage.page_url) (<code>[str](#str)</code>) – 
- [**poster_id**](#lboxdlib.actions.PosteritatiResolvedImage.poster_id) (<code>[str](#str)</code>) – 
- [**title**](#lboxdlib.actions.PosteritatiResolvedImage.title) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 

##### `lboxdlib.actions.PosteritatiResolvedImage.canonical_url`

```python
canonical_url: str
```

##### `lboxdlib.actions.PosteritatiResolvedImage.image_url`

```python
image_url: Optional[str]
```

##### `lboxdlib.actions.PosteritatiResolvedImage.page_url`

```python
page_url: str
```

##### `lboxdlib.actions.PosteritatiResolvedImage.poster_id`

```python
poster_id: str
```

##### `lboxdlib.actions.PosteritatiResolvedImage.title`

```python
title: Optional[str] = None
```

#### `lboxdlib.actions.ReviewLikeStateHydrationError`

Bases: <code>[RuntimeError](#RuntimeError)</code>

Raised when Letterboxd review liked-state metadata is invalid.

#### `lboxdlib.actions.UpdateProfileError`

```python
UpdateProfileError(result)
```

Bases: <code>[RuntimeError](#RuntimeError)</code>

**Attributes:**

- [**result**](#lboxdlib.actions.UpdateProfileError.result) – 

##### `lboxdlib.actions.UpdateProfileError.result`

```python
result = result
```

#### `lboxdlib.actions.UpdateProfileResult`

```python
UpdateProfileResult(result, csrf, messages, error_codes, error_fields, raw, show_adult_content, facebook_page, instagram_page, imdb_page, youtube_page, tiktok_page, bluesky_page, threads_page)
```

**Functions:**

- [**from_payload**](#lboxdlib.actions.UpdateProfileResult.from_payload) – 

**Attributes:**

- [**bluesky_page**](#lboxdlib.actions.UpdateProfileResult.bluesky_page) (<code>[str](#str) | None</code>) – 
- [**csrf**](#lboxdlib.actions.UpdateProfileResult.csrf) (<code>[str](#str) | None</code>) – 
- [**error_codes**](#lboxdlib.actions.UpdateProfileResult.error_codes) (<code>[tuple](#tuple)[[str](#str), ...]</code>) – 
- [**error_fields**](#lboxdlib.actions.UpdateProfileResult.error_fields) (<code>[tuple](#tuple)[[str](#str), ...]</code>) – 
- [**facebook_page**](#lboxdlib.actions.UpdateProfileResult.facebook_page) (<code>[str](#str) | None</code>) – 
- [**imdb_page**](#lboxdlib.actions.UpdateProfileResult.imdb_page) (<code>[str](#str) | None</code>) – 
- [**instagram_page**](#lboxdlib.actions.UpdateProfileResult.instagram_page) (<code>[str](#str) | None</code>) – 
- [**messages**](#lboxdlib.actions.UpdateProfileResult.messages) (<code>[tuple](#tuple)[[str](#str), ...]</code>) – 
- [**ok**](#lboxdlib.actions.UpdateProfileResult.ok) (<code>[bool](#bool)</code>) – 
- [**raw**](#lboxdlib.actions.UpdateProfileResult.raw) (<code>[dict](#dict)[[str](#str), [Any](#typing.Any)]</code>) – 
- [**result**](#lboxdlib.actions.UpdateProfileResult.result) (<code>[bool](#bool)</code>) – 
- [**show_adult_content**](#lboxdlib.actions.UpdateProfileResult.show_adult_content) (<code>[bool](#bool) | None</code>) – 
- [**threads_page**](#lboxdlib.actions.UpdateProfileResult.threads_page) (<code>[str](#str) | None</code>) – 
- [**tiktok_page**](#lboxdlib.actions.UpdateProfileResult.tiktok_page) (<code>[str](#str) | None</code>) – 
- [**youtube_page**](#lboxdlib.actions.UpdateProfileResult.youtube_page) (<code>[str](#str) | None</code>) – 

##### `lboxdlib.actions.UpdateProfileResult.bluesky_page`

```python
bluesky_page: str | None
```

##### `lboxdlib.actions.UpdateProfileResult.csrf`

```python
csrf: str | None
```

##### `lboxdlib.actions.UpdateProfileResult.error_codes`

```python
error_codes: tuple[str, ...]
```

##### `lboxdlib.actions.UpdateProfileResult.error_fields`

```python
error_fields: tuple[str, ...]
```

##### `lboxdlib.actions.UpdateProfileResult.facebook_page`

```python
facebook_page: str | None
```

##### `lboxdlib.actions.UpdateProfileResult.from_payload`

```python
from_payload(payload)
```

##### `lboxdlib.actions.UpdateProfileResult.imdb_page`

```python
imdb_page: str | None
```

##### `lboxdlib.actions.UpdateProfileResult.instagram_page`

```python
instagram_page: str | None
```

##### `lboxdlib.actions.UpdateProfileResult.messages`

```python
messages: tuple[str, ...]
```

##### `lboxdlib.actions.UpdateProfileResult.ok`

```python
ok: bool
```

##### `lboxdlib.actions.UpdateProfileResult.raw`

```python
raw: dict[str, Any]
```

##### `lboxdlib.actions.UpdateProfileResult.result`

```python
result: bool
```

##### `lboxdlib.actions.UpdateProfileResult.show_adult_content`

```python
show_adult_content: bool | None
```

##### `lboxdlib.actions.UpdateProfileResult.threads_page`

```python
threads_page: str | None
```

##### `lboxdlib.actions.UpdateProfileResult.tiktok_page`

```python
tiktok_page: str | None
```

##### `lboxdlib.actions.UpdateProfileResult.youtube_page`

```python
youtube_page: str | None
```

#### `lboxdlib.actions.add_to_watchlist`

```python
add_to_watchlist(session, lid, slug=None)
```

Add a film to the user's watchlist.

lid  = Letterboxd short code, e.g. "Tywk"
slug = film slug, used only for Referer when available

#### `lboxdlib.actions.batch_follow_users`

```python
batch_follow_users = follow_users
```

#### `lboxdlib.actions.batch_unfollow_users`

```python
batch_unfollow_users = unfollow_users
```

#### `lboxdlib.actions.build_create_diary_payload`

```python
build_create_diary_payload(film_or_production_id, *, rating=None, review_text=None, tags=None, viewing_date=None, rewatch=False, like=False, contains_spoilers=False)
```

Build the proven CREATE payload.

<details class="minimal-useful-payload" open markdown="1">
<summary>Minimal useful payload</summary>

{
    "productionId": "MDJY",
    "diaryDetails": {"diaryDate": "YYYY-MM-DD", "rewatch": False},
    "tags": [],
    "like": False,
    "rating": 3,
}

</details>

<details class="when-review_text-is-present" open markdown="1">
<summary>When review_text is present</summary>

"review": {"text": review_text, "containsSpoilers": bool}

</details>

#### `lboxdlib.actions.build_update_diary_payload`

```python
build_update_diary_payload(entry=None, *, base_payload=None, rating=UNSET, review_text=UNSET, tags=UNSET, viewing_date=UNSET, rewatch=UNSET, like=UNSET, contains_spoilers=UNSET, privacy_policy=UNSET)
```

Build the proven UPDATE payload.

Observed PATCH traffic sent the full editable state, not a sparse patch.
This builder therefore starts from a known base payload and applies changes.

<details class="preferred" open markdown="1">
<summary>Preferred</summary>

build_update_diary_payload(entry, review_text="New text")

</details>

<details class="if-no-diaryentryresult-is-available" open markdown="1">
<summary>If no DiaryEntryResult is available</summary>

build_update_diary_payload(base_payload=existing_payload, like=True)

</details>

#### `lboxdlib.actions.change_password`

```python
change_password(session, current_password, new_password, *, confirm_password=None, save=True, validate=True, raise_on_error=True)
```

Change the password for the authenticated Letterboxd account.

**Parameters:**

- **session** (<code>[LBoxdSession](#lboxdlib.auth.LBoxdSession)</code>) – 
Authenticated LBoxdSession.
- **current_password** (<code>[str](#str)</code>) – 
Current Letterboxd password.
- **new_password** (<code>[str](#str)</code>) – 
Desired new password.
- **confirm_password** (<code>[str](#str) | None</code>) – 
Confirmation value sent to Letterboxd. Defaults to new_password.
Exposed mainly for tests or for deliberately surfacing mismatch errors.
- **save** (<code>[bool](#bool)</code>) – 
If True, persist updated cookies to session.json_path after success.
- **validate** (<code>[bool](#bool)</code>) – 
If True, perform a protected GET after success to ensure the updated
cookie jar still represents a signed-in session.
- **raise_on_error** (<code>[bool](#bool)</code>) – 
If True, raise ChangePasswordError when Letterboxd returns result=false.

**Returns:**

- <code>[ChangePasswordResult](#lboxdlib.actions.settings.ChangePasswordResult)</code> – ChangePasswordResult containing Letterboxd's messages/error codes.

#### `lboxdlib.actions.choose_last_media`

```python
choose_last_media(session, film_slug, media_type, *, object_id='', object_only=None, csrf=None)
```

<details class="convenience-method-for-tests" open markdown="1">
<summary>Convenience method for tests</summary>

fetch picker -> select the last non-default item -> POST customization.

</details>

#### `lboxdlib.actions.comments`

Authenticated Letterboxd review-comment mutations.

The request shapes in this module are based on observed Letterboxd web traffic.
All functions require a caller-supplied authenticated session. They never create
or replace a session, and they deliberately avoid supplying browser headers that
curl_cffi can manage itself.

Observed endpoints:

POST COMMENT
    POST /s/viewing:{viewing_id}/add-comment
    form: __csrf, comment

EDIT COMMENT
    POST /ajax/viewingComment:{comment_id}/update-comment/
    form: __csrf, comment

DELETE COMMENT
    POST /ajax/viewingComment:{comment_id}/delete-comment/
    form: __csrf

The server returns JSON containing at least ``result``, ``csrf``, ``messages``,
``errorCodes``, and ``errorFields`` for the captured successful mutations.
Posting may additionally return ``audienceMemberState``. These dictionaries are
returned unchanged so callers retain the complete Letterboxd response.

**Functions:**

- [**delete_comment**](#lboxdlib.actions.comments.delete_comment) – Delete an existing Letterboxd review comment.
- [**edit_comment**](#lboxdlib.actions.comments.edit_comment) – Replace the text of an existing Letterboxd review comment.
- [**post_comment**](#lboxdlib.actions.comments.post_comment) – Post a comment to a Letterboxd review/viewing.

##### `lboxdlib.actions.comments.delete_comment`

```python
delete_comment(session, comment_id)
```

Delete an existing Letterboxd review comment.

**Parameters:**

- **session** (<code>[Any](#typing.Any)</code>) – 
Caller-supplied authenticated curl_cffi Session or compatible
LBoxdSession wrapper.
- **comment_id** (<code>[int](#int) | [str](#str)</code>) – 
Numeric id from the ``viewingComment:{comment_id}`` identifier.

**Returns:**

- <code>[dict](#dict)[[str](#str), [Any](#typing.Any)]</code> – Letterboxd's decoded JSON response unchanged.

##### `lboxdlib.actions.comments.edit_comment`

```python
edit_comment(session, comment_id, comment)
```

Replace the text of an existing Letterboxd review comment.

Letterboxd's observed browser request uses POST rather than PATCH for this
mutation.

**Parameters:**

- **session** (<code>[Any](#typing.Any)</code>) – 
Caller-supplied authenticated curl_cffi Session or compatible
LBoxdSession wrapper.
- **comment_id** (<code>[int](#int) | [str](#str)</code>) – 
Numeric id from the ``viewingComment:{comment_id}`` identifier.
- **comment** (<code>[str](#str)</code>) – 
Replacement comment text.

**Returns:**

- <code>[dict](#dict)[[str](#str), [Any](#typing.Any)]</code> – Letterboxd's decoded JSON response unchanged.

##### `lboxdlib.actions.comments.post_comment`

```python
post_comment(session, viewing_id, comment)
```

Post a comment to a Letterboxd review/viewing.

**Parameters:**

- **session** (<code>[Any](#typing.Any)</code>) – 
Caller-supplied authenticated curl_cffi Session or compatible
LBoxdSession wrapper.
- **viewing_id** (<code>[int](#int) | [str](#str)</code>) – 
Numeric Letterboxd viewing id used by the review comment endpoint.
- **comment** (<code>[str](#str)</code>) – 
Comment text to submit.

**Returns:**

- <code>[dict](#dict)[[str](#str), [Any](#typing.Any)]</code> – Letterboxd's decoded JSON response unchanged.

#### `lboxdlib.actions.customize`

**Classes:**

- [**LetterboxdCSRFError**](#lboxdlib.actions.customize.LetterboxdCSRFError) – 
- [**LetterboxdMediaError**](#lboxdlib.actions.customize.LetterboxdMediaError) – 
- [**MediaChoice**](#lboxdlib.actions.customize.MediaChoice) – 
- [**MediaPicker**](#lboxdlib.actions.customize.MediaPicker) – Parsed poster/backdrop picker.
- [**PosteritatiResolvedImage**](#lboxdlib.actions.customize.PosteritatiResolvedImage) – 

**Functions:**

- [**choose_last_media**](#lboxdlib.actions.customize.choose_last_media) – Convenience method for tests:
- [**customize_backdrop**](#lboxdlib.actions.customize.customize_backdrop) – Convenience wrapper:
- [**customize_media**](#lboxdlib.actions.customize.customize_media) – Submit a poster/backdrop choice to Letterboxd.
- [**customize_poster**](#lboxdlib.actions.customize.customize_poster) – Convenience wrapper:
- [**fetch_media_picker**](#lboxdlib.actions.customize.fetch_media_picker) – Fetch Letterboxd poster/backdrop picker HTML.
- [**get_media_picker**](#lboxdlib.actions.customize.get_media_picker) – 
- [**infer_letterboxd_numeric_id_from_preview_url**](#lboxdlib.actions.customize.infer_letterboxd_numeric_id_from_preview_url) – Extract the Letterboxd numeric film ID from observed resized URLs.
- [**letterboxd_alternative_preview_url**](#lboxdlib.actions.customize.letterboxd_alternative_preview_url) – Generate a Letterboxd resized alternative preview URL.
- [**parse_media_picker**](#lboxdlib.actions.customize.parse_media_picker) – Parse Letterboxd poster/backdrop picker HTML.
- [**posteritati_page_url**](#lboxdlib.actions.customize.posteritati_page_url) – Letterboxd source='posteritati' posterId appears to map to:
- [**resolve_posteritati_image**](#lboxdlib.actions.customize.resolve_posteritati_image) – Resolve a Letterboxd Posteritati posterId to the actual Posteritati CDN image.
- [**split_letterboxd_numeric_id**](#lboxdlib.actions.customize.split_letterboxd_numeric_id) – Letterboxd resized image URLs split the internal numeric film ID into digits.
- [**strip_image_extension**](#lboxdlib.actions.customize.strip_image_extension) – /abc123.jpg -> abc123
- [**summarize_choices**](#lboxdlib.actions.customize.summarize_choices) – Display-independent summary for logging/testing.
- [**tmdb_image_url**](#lboxdlib.actions.customize.tmdb_image_url) – Build a direct TMDB image URL from a TMDB file_path.

**Attributes:**

- [**BASE_URL**](#lboxdlib.actions.customize.BASE_URL) – 
- [**MediaType**](#lboxdlib.actions.customize.MediaType) – 
- [**TMDB_IMAGE_BASE**](#lboxdlib.actions.customize.TMDB_IMAGE_BASE) – 

##### `lboxdlib.actions.customize.BASE_URL`

```python
BASE_URL = 'https://letterboxd.com'
```

##### `lboxdlib.actions.customize.LetterboxdCSRFError`

Bases: <code>[LetterboxdMediaError](#lboxdlib.actions.customize.LetterboxdMediaError)</code>

##### `lboxdlib.actions.customize.LetterboxdMediaError`

Bases: <code>[RuntimeError](#RuntimeError)</code>

##### `lboxdlib.actions.customize.MediaChoice`

```python
MediaChoice(media_id, source, media_type, lang=None, aspect_ratio=None, popularity=None, preview_url=None, film_numeric_id=None, film_slug=None, is_default=False, is_selected=False, is_global_selected=False)
```

**Functions:**

- [**best_image_url**](#lboxdlib.actions.customize.MediaChoice.best_image_url) – Best usable image URL.
- [**generated_letterboxd_preview_url**](#lboxdlib.actions.customize.MediaChoice.generated_letterboxd_preview_url) – 
- [**posteritati_page_url**](#lboxdlib.actions.customize.MediaChoice.posteritati_page_url) – 
- [**resolve_posteritati_image_url**](#lboxdlib.actions.customize.MediaChoice.resolve_posteritati_image_url) – 
- [**source_image_url**](#lboxdlib.actions.customize.MediaChoice.source_image_url) – Direct-ish source image URL.
- [**tmdb_url**](#lboxdlib.actions.customize.MediaChoice.tmdb_url) – 

**Attributes:**

- [**aspect_ratio**](#lboxdlib.actions.customize.MediaChoice.aspect_ratio) (<code>[Optional](#typing.Optional)[[float](#float)]</code>) – 
- [**film_numeric_id**](#lboxdlib.actions.customize.MediaChoice.film_numeric_id) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**film_slug**](#lboxdlib.actions.customize.MediaChoice.film_slug) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**is_default**](#lboxdlib.actions.customize.MediaChoice.is_default) (<code>[bool](#bool)</code>) – 
- [**is_global_selected**](#lboxdlib.actions.customize.MediaChoice.is_global_selected) (<code>[bool](#bool)</code>) – 
- [**is_selected**](#lboxdlib.actions.customize.MediaChoice.is_selected) (<code>[bool](#bool)</code>) – 
- [**lang**](#lboxdlib.actions.customize.MediaChoice.lang) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**media_id**](#lboxdlib.actions.customize.MediaChoice.media_id) (<code>[str](#str)</code>) – 
- [**media_type**](#lboxdlib.actions.customize.MediaChoice.media_type) (<code>[MediaType](#lboxdlib.actions.customize.MediaType)</code>) – 
- [**popularity**](#lboxdlib.actions.customize.MediaChoice.popularity) (<code>[Optional](#typing.Optional)[[int](#int)]</code>) – 
- [**preview_url**](#lboxdlib.actions.customize.MediaChoice.preview_url) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**source**](#lboxdlib.actions.customize.MediaChoice.source) (<code>[str](#str)</code>) – 

###### `lboxdlib.actions.customize.MediaChoice.aspect_ratio`

```python
aspect_ratio: Optional[float] = None
```

###### `lboxdlib.actions.customize.MediaChoice.best_image_url`

```python
best_image_url(*, session=None)
```

Best usable image URL.

<details class="preference-order" open markdown="1">
<summary>Preference order</summary>

1. Letterboxd picker preview URL
2. Reconstructed Letterboxd resized URL
3. TMDB direct URL / Posteritati CDN URL if session is provided

</details>

###### `lboxdlib.actions.customize.MediaChoice.film_numeric_id`

```python
film_numeric_id: Optional[str] = None
```

###### `lboxdlib.actions.customize.MediaChoice.film_slug`

```python
film_slug: Optional[str] = None
```

###### `lboxdlib.actions.customize.MediaChoice.generated_letterboxd_preview_url`

```python
generated_letterboxd_preview_url()
```

###### `lboxdlib.actions.customize.MediaChoice.is_default`

```python
is_default: bool = False
```

###### `lboxdlib.actions.customize.MediaChoice.is_global_selected`

```python
is_global_selected: bool = False
```

###### `lboxdlib.actions.customize.MediaChoice.is_selected`

```python
is_selected: bool = False
```

###### `lboxdlib.actions.customize.MediaChoice.lang`

```python
lang: Optional[str] = None
```

###### `lboxdlib.actions.customize.MediaChoice.media_id`

```python
media_id: str
```

###### `lboxdlib.actions.customize.MediaChoice.media_type`

```python
media_type: MediaType
```

###### `lboxdlib.actions.customize.MediaChoice.popularity`

```python
popularity: Optional[int] = None
```

###### `lboxdlib.actions.customize.MediaChoice.posteritati_page_url`

```python
posteritati_page_url()
```

###### `lboxdlib.actions.customize.MediaChoice.preview_url`

```python
preview_url: Optional[str] = None
```

###### `lboxdlib.actions.customize.MediaChoice.resolve_posteritati_image_url`

```python
resolve_posteritati_image_url(session)
```

###### `lboxdlib.actions.customize.MediaChoice.source`

```python
source: str
```

###### `lboxdlib.actions.customize.MediaChoice.source_image_url`

```python
source_image_url(*, session=None)
```

Direct-ish source image URL.

<details class="tmdb" open markdown="1">
<summary>TMDB</summary>

Generated directly.

</details>

<details class="posteritati" open markdown="1">
<summary>Posteritati</summary>

Requires fetching the Posteritati page, because posterId maps to
the Posteritati page, not directly to the CDN image path.

</details>

###### `lboxdlib.actions.customize.MediaChoice.tmdb_url`

```python
tmdb_url(*, poster_size='w500', backdrop_size='w780')
```

##### `lboxdlib.actions.customize.MediaPicker`

```python
MediaPicker(film_slug, media_type, action, action_url, default_media_item_id, selected_media_item_id, global_selected_media_item_id, default_object_only_selection, object_id='', film_numeric_id=None, choices=None)
```

Parsed poster/backdrop picker.

**Functions:**

- [**get_choice**](#lboxdlib.actions.customize.MediaPicker.get_choice) – 

**Attributes:**

- [**action**](#lboxdlib.actions.customize.MediaPicker.action) (<code>[str](#str)</code>) – 
- [**action_url**](#lboxdlib.actions.customize.MediaPicker.action_url) (<code>[str](#str)</code>) – 
- [**choices**](#lboxdlib.actions.customize.MediaPicker.choices) (<code>[list](#list)[[MediaChoice](#lboxdlib.actions.customize.MediaChoice)] | None</code>) – 
- [**default_media_item_id**](#lboxdlib.actions.customize.MediaPicker.default_media_item_id) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**default_object_only_selection**](#lboxdlib.actions.customize.MediaPicker.default_object_only_selection) (<code>[bool](#bool)</code>) – 
- [**film_numeric_id**](#lboxdlib.actions.customize.MediaPicker.film_numeric_id) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**film_slug**](#lboxdlib.actions.customize.MediaPicker.film_slug) (<code>[str](#str)</code>) – 
- [**global_selected_media_item_id**](#lboxdlib.actions.customize.MediaPicker.global_selected_media_item_id) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**last_choice**](#lboxdlib.actions.customize.MediaPicker.last_choice) (<code>[MediaChoice](#lboxdlib.actions.customize.MediaChoice)</code>) – 
- [**media_type**](#lboxdlib.actions.customize.MediaPicker.media_type) (<code>[MediaType](#lboxdlib.actions.customize.MediaType)</code>) – 
- [**object_id**](#lboxdlib.actions.customize.MediaPicker.object_id) (<code>[str](#str)</code>) – 
- [**selected_choice**](#lboxdlib.actions.customize.MediaPicker.selected_choice) (<code>[Optional](#typing.Optional)[[MediaChoice](#lboxdlib.actions.customize.MediaChoice)]</code>) – 
- [**selected_media_item_id**](#lboxdlib.actions.customize.MediaPicker.selected_media_item_id) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 

###### `lboxdlib.actions.customize.MediaPicker.action`

```python
action: str
```

###### `lboxdlib.actions.customize.MediaPicker.action_url`

```python
action_url: str
```

###### `lboxdlib.actions.customize.MediaPicker.choices`

```python
choices: list[MediaChoice] | None = None
```

###### `lboxdlib.actions.customize.MediaPicker.default_media_item_id`

```python
default_media_item_id: Optional[str]
```

###### `lboxdlib.actions.customize.MediaPicker.default_object_only_selection`

```python
default_object_only_selection: bool
```

###### `lboxdlib.actions.customize.MediaPicker.film_numeric_id`

```python
film_numeric_id: Optional[str] = None
```

###### `lboxdlib.actions.customize.MediaPicker.film_slug`

```python
film_slug: str
```

###### `lboxdlib.actions.customize.MediaPicker.get_choice`

```python
get_choice(media_id, *, source=None)
```

###### `lboxdlib.actions.customize.MediaPicker.global_selected_media_item_id`

```python
global_selected_media_item_id: Optional[str]
```

###### `lboxdlib.actions.customize.MediaPicker.last_choice`

```python
last_choice: MediaChoice
```

###### `lboxdlib.actions.customize.MediaPicker.media_type`

```python
media_type: MediaType
```

###### `lboxdlib.actions.customize.MediaPicker.object_id`

```python
object_id: str = ''
```

###### `lboxdlib.actions.customize.MediaPicker.selected_choice`

```python
selected_choice: Optional[MediaChoice]
```

###### `lboxdlib.actions.customize.MediaPicker.selected_media_item_id`

```python
selected_media_item_id: Optional[str]
```

##### `lboxdlib.actions.customize.MediaType`

```python
MediaType = Literal['poster', 'backdrop']
```

##### `lboxdlib.actions.customize.PosteritatiResolvedImage`

```python
PosteritatiResolvedImage(poster_id, page_url, canonical_url, image_url, title=None)
```

**Attributes:**

- [**canonical_url**](#lboxdlib.actions.customize.PosteritatiResolvedImage.canonical_url) (<code>[str](#str)</code>) – 
- [**image_url**](#lboxdlib.actions.customize.PosteritatiResolvedImage.image_url) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**page_url**](#lboxdlib.actions.customize.PosteritatiResolvedImage.page_url) (<code>[str](#str)</code>) – 
- [**poster_id**](#lboxdlib.actions.customize.PosteritatiResolvedImage.poster_id) (<code>[str](#str)</code>) – 
- [**title**](#lboxdlib.actions.customize.PosteritatiResolvedImage.title) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 

###### `lboxdlib.actions.customize.PosteritatiResolvedImage.canonical_url`

```python
canonical_url: str
```

###### `lboxdlib.actions.customize.PosteritatiResolvedImage.image_url`

```python
image_url: Optional[str]
```

###### `lboxdlib.actions.customize.PosteritatiResolvedImage.page_url`

```python
page_url: str
```

###### `lboxdlib.actions.customize.PosteritatiResolvedImage.poster_id`

```python
poster_id: str
```

###### `lboxdlib.actions.customize.PosteritatiResolvedImage.title`

```python
title: Optional[str] = None
```

##### `lboxdlib.actions.customize.TMDB_IMAGE_BASE`

```python
TMDB_IMAGE_BASE = 'https://image.tmdb.org/t/p'
```

##### `lboxdlib.actions.customize.choose_last_media`

```python
choose_last_media(session, film_slug, media_type, *, object_id='', object_only=None, csrf=None)
```

<details class="convenience-method-for-tests" open markdown="1">
<summary>Convenience method for tests</summary>

fetch picker -> select the last non-default item -> POST customization.

</details>

##### `lboxdlib.actions.customize.customize_backdrop`

```python
customize_backdrop(session, film_slug, backdrop_id, *, source=None, object_id='', object_only=None, csrf=None)
```

<details class="convenience-wrapper" open markdown="1">
<summary>Convenience wrapper</summary>

fetch backdrop picker -> find backdrop -> POST customize-backdrop.

</details>

<details class="for-film-level" open markdown="1">
<summary>For film-level</summary>

object_id=""
object_only=False

</details>

<details class="for-list-entry-specific" open markdown="1">
<summary>For list-entry-specific</summary>

object_id="filmListEntry:<id>"
object_only=True

</details>

##### `lboxdlib.actions.customize.customize_media`

```python
customize_media(session, picker, choice, *, source=None, csrf=None, object_id=None, object_only=None, retry_on_csrf=True)
```

Submit a poster/backdrop choice to Letterboxd.

<details class="choice" open markdown="1">
<summary>choice</summary>

Either a MediaChoice object, or a media_id string.
If using a string and duplicate media_id values ever exist, pass source too.

</details>

<details class="object_id" open markdown="1">
<summary>object_id</summary>

None -> use picker.object_id.
""   -> film-level.
"filmListEntry:4756063327" -> list-entry-specific.

</details>

<details class="object_only" open markdown="1">
<summary>object_only</summary>

None -> use picker.default_object_only_selection.
False -> film-level/global preference.
True  -> object-specific preference.

</details>

<details class="retry_on_csrf" open markdown="1">
<summary>retry_on_csrf</summary>

If Letterboxd returns {"errorCodes":["csrf"], "csrf":"..."},
retry once with the returned token.

</details>

##### `lboxdlib.actions.customize.customize_poster`

```python
customize_poster(session, film_slug, poster_id, *, source=None, object_id='', object_only=None, csrf=None)
```

<details class="convenience-wrapper" open markdown="1">
<summary>Convenience wrapper</summary>

fetch poster picker -> find poster -> POST customize-poster.

</details>

<details class="for-film-level" open markdown="1">
<summary>For film-level</summary>

object_id=""
object_only=False

</details>

<details class="for-list-entry-specific" open markdown="1">
<summary>For list-entry-specific</summary>

object_id="filmListEntry:<id>"
object_only=True

</details>

##### `lboxdlib.actions.customize.fetch_media_picker`

```python
fetch_media_picker(session, film_slug, media_type, *, object_id='')
```

Fetch Letterboxd poster/backdrop picker HTML.

<details class="media_type" open markdown="1">
<summary>media_type</summary>

"poster"   -> /film/{slug}/poster-picker/?objectId=...
"backdrop" -> /film/{slug}/backdrop-picker/?objectId=...

</details>

<details class="object_id" open markdown="1">
<summary>object_id</summary>

"" for film-level picker.
e.g. "filmListEntry:4756063327" for list-entry-specific context.

</details>

##### `lboxdlib.actions.customize.get_media_picker`

```python
get_media_picker(session, film_slug, media_type, *, object_id='', film_numeric_id=None)
```

##### `lboxdlib.actions.customize.infer_letterboxd_numeric_id_from_preview_url`

```python
infer_letterboxd_numeric_id_from_preview_url(url)
```

Extract the Letterboxd numeric film ID from observed resized URLs.

**Examples:**

.../alternative-backdrop/2/8/1/9/5/tmdb/... -> 28195
.../alternative-poster/5/1/7/1/9/p/...      -> 51719

Returns None if the pattern cannot be recognized.

##### `lboxdlib.actions.customize.letterboxd_alternative_preview_url`

```python
letterboxd_alternative_preview_url(*, media_type, film_numeric_id, source, media_id, film_slug=None)
```

Generate a Letterboxd resized alternative preview URL.

Prefer the picker's parsed <img src> when available. This function exists
for later reconstruction when you only have source + media_id + film id.

Observed patterns:

<details class="tmdb-poster" open markdown="1">
<summary>TMDB poster</summary>

/alternative-poster/<digits>/p/<tmdb_key>-0-300-0-450-crop.jpg

</details>

<details class="posteritati-poster" open markdown="1">
<summary>Posteritati poster</summary>

/alternative-poster/<digits>/ptt/<posteritati_id>/<film_slug>-md-web-0-300-0-450-crop.jpg

</details>

<details class="tmdb-backdrop" open markdown="1">
<summary>TMDB backdrop</summary>

/alternative-backdrop/<digits>/tmdb/<tmdb_key>-480-480-270-270-crop-000000.jpg

</details>

Posteritati backdrops are not confirmed in the captured DOM. If Letterboxd
later exposes data-source='posteritati' for backdrops, capture the picker
img src and store it rather than guessing.

##### `lboxdlib.actions.customize.parse_media_picker`

```python
parse_media_picker(html_text, *, film_slug=None, object_id='', film_numeric_id=None)
```

Parse Letterboxd poster/backdrop picker HTML.

<details class="supports" open markdown="1">
<summary>Supports</summary>

.js-poster-picker    with data-poster-picker-options
.js-backdrop-picker  with data-backdrop-picker-options

</details>

##### `lboxdlib.actions.customize.posteritati_page_url`

```python
posteritati_page_url(posteritati_id)
```

Letterboxd source='posteritati' posterId appears to map to:
    https://posteritati.com/poster/{posterId}

##### `lboxdlib.actions.customize.resolve_posteritati_image`

```python
resolve_posteritati_image(session, posteritati_id)
```

Resolve a Letterboxd Posteritati posterId to the actual Posteritati CDN image.

<details class="important" open markdown="1">
<summary>Important</summary>

The CDN image path is not safely derivable from the public posterId.
Fetch the Posteritati page and parse the <img> instead.

</details>

<details class="looks-for" open markdown="1">
<summary>Looks for</summary>

<img alt="Full screen image of product" src="https://cdn.posteritati.com/posters/...">

</details>

with fallbacks for other cdn.posteritati.com poster images.

##### `lboxdlib.actions.customize.split_letterboxd_numeric_id`

```python
split_letterboxd_numeric_id(numeric_id)
```

Letterboxd resized image URLs split the internal numeric film ID into digits.

**Examples:**

28195 -> '2/8/1/9/5'
51719 -> '5/1/7/1/9'

##### `lboxdlib.actions.customize.strip_image_extension`

```python
strip_image_extension(path_or_name)
```

/abc123.jpg -> abc123
abc123.jpg  -> abc123
47092       -> 47092

##### `lboxdlib.actions.customize.summarize_choices`

```python
summarize_choices(choices)
```

Display-independent summary for logging/testing.

##### `lboxdlib.actions.customize.tmdb_image_url`

```python
tmdb_image_url(path, *, size='w500')
```

Build a direct TMDB image URL from a TMDB file_path.

**Examples:**

/abc.jpg -> https://image.tmdb.org/t/p/w500/abc.jpg
abc.jpg  -> https://image.tmdb.org/t/p/w500/abc.jpg

#### `lboxdlib.actions.customize_backdrop`

```python
customize_backdrop(session, film_slug, backdrop_id, *, source=None, object_id='', object_only=None, csrf=None)
```

<details class="convenience-wrapper" open markdown="1">
<summary>Convenience wrapper</summary>

fetch backdrop picker -> find backdrop -> POST customize-backdrop.

</details>

<details class="for-film-level" open markdown="1">
<summary>For film-level</summary>

object_id=""
object_only=False

</details>

<details class="for-list-entry-specific" open markdown="1">
<summary>For list-entry-specific</summary>

object_id="filmListEntry:<id>"
object_only=True

</details>

#### `lboxdlib.actions.customize_media`

```python
customize_media(session, picker, choice, *, source=None, csrf=None, object_id=None, object_only=None, retry_on_csrf=True)
```

Submit a poster/backdrop choice to Letterboxd.

<details class="choice" open markdown="1">
<summary>choice</summary>

Either a MediaChoice object, or a media_id string.
If using a string and duplicate media_id values ever exist, pass source too.

</details>

<details class="object_id" open markdown="1">
<summary>object_id</summary>

None -> use picker.object_id.
""   -> film-level.
"filmListEntry:4756063327" -> list-entry-specific.

</details>

<details class="object_only" open markdown="1">
<summary>object_only</summary>

None -> use picker.default_object_only_selection.
False -> film-level/global preference.
True  -> object-specific preference.

</details>

<details class="retry_on_csrf" open markdown="1">
<summary>retry_on_csrf</summary>

If Letterboxd returns {"errorCodes":["csrf"], "csrf":"..."},
retry once with the returned token.

</details>

#### `lboxdlib.actions.customize_poster`

```python
customize_poster(session, film_slug, poster_id, *, source=None, object_id='', object_only=None, csrf=None)
```

<details class="convenience-wrapper" open markdown="1">
<summary>Convenience wrapper</summary>

fetch poster picker -> find poster -> POST customize-poster.

</details>

<details class="for-film-level" open markdown="1">
<summary>For film-level</summary>

object_id=""
object_only=False

</details>

<details class="for-list-entry-specific" open markdown="1">
<summary>For list-entry-specific</summary>

object_id="filmListEntry:<id>"
object_only=True

</details>

#### `lboxdlib.actions.delete_comment`

```python
delete_comment(session, comment_id)
```

Delete an existing Letterboxd review comment.

**Parameters:**

- **session** (<code>[Any](#typing.Any)</code>) – 
Caller-supplied authenticated curl_cffi Session or compatible
LBoxdSession wrapper.
- **comment_id** (<code>[int](#int) | [str](#str)</code>) – 
Numeric id from the ``viewingComment:{comment_id}`` identifier.

**Returns:**

- <code>[dict](#dict)[[str](#str), [Any](#typing.Any)]</code> – Letterboxd's decoded JSON response unchanged.

#### `lboxdlib.actions.delete_diary_entry`

```python
delete_diary_entry(session, entry, *, referer='https://letterboxd.com/')
```

Delete a Letterboxd diary/review entry.

<details class="preferred" open markdown="1">
<summary>Preferred</summary>

delete_diary_entry(session, created_or_updated_result)

</details>

<details class="also-valid" open markdown="1">
<summary>Also valid</summary>

delete_diary_entry(session, 1358500807)
delete_diary_entry(session, "viewing:1358500807")

</details>

<details class="not-valid" open markdown="1">
<summary>Not valid</summary>

delete_diary_entry(session, "ePmttr")

</details>

<details class="route" open markdown="1">
<summary>Route</summary>

POST /s/viewing:{viewing_id}/delete

</details>

<details class="success-signal" open markdown="1">
<summary>Success signal</summary>

302 redirect to a diary page.

</details>

#### `lboxdlib.actions.diary`

Letterboxd diary entry helpers.

Proven traffic covered here:

<details class="create" open markdown="1">
<summary>CREATE</summary>

POST https://letterboxd.com/api/v0/production-log-entries

</details>

<details class="update" open markdown="1">
<summary>UPDATE</summary>

PATCH https://letterboxd.com/api/v0/production-log-entry/{entry_id}

</details>

<details class="delete" open markdown="1">
<summary>DELETE</summary>

POST https://letterboxd.com/s/viewing:{viewing_id}/delete
form body: __csrf={csrf}

</details>

<details class="notes" open markdown="1">
<summary>Notes</summary>

- CREATE/UPDATE use the API log-entry id, e.g. "ePmttr".
- DELETE uses the numeric viewing id, e.g. 1358500807.
- The numeric viewing id is discoverable from the public review/diary page DOM.

</details>

**Classes:**

- [**DiaryEntryResult**](#lboxdlib.actions.diary.DiaryEntryResult) – Result wrapper for created/updated diary entries.
- [**HasLid**](#lboxdlib.actions.diary.HasLid) – Minimal FilmSummary-like shape needed by this module.

**Functions:**

- [**build_create_diary_payload**](#lboxdlib.actions.diary.build_create_diary_payload) – Build the proven CREATE payload.
- [**build_update_diary_payload**](#lboxdlib.actions.diary.build_update_diary_payload) – Build the proven UPDATE payload.
- [**delete_diary_entry**](#lboxdlib.actions.diary.delete_diary_entry) – Delete a Letterboxd diary/review entry.
- [**extract_viewing_id_from_html**](#lboxdlib.actions.diary.extract_viewing_id_from_html) – Extract the numeric viewing id from a Letterboxd diary/review page DOM.
- [**get_viewing_id_from_review_url**](#lboxdlib.actions.diary.get_viewing_id_from_review_url) – Fetch a Letterboxd diary/review URL and extract its numeric viewing id.
- [**save_diary_entry**](#lboxdlib.actions.diary.save_diary_entry) – Create a Letterboxd diary entry.
- [**update_diary_entry**](#lboxdlib.actions.diary.update_diary_entry) – Update an existing Letterboxd diary entry.

**Attributes:**

- [**CREATE_LOG_ENTRY_URL**](#lboxdlib.actions.diary.CREATE_LOG_ENTRY_URL) – 
- [**DELETE_VIEWING_URL**](#lboxdlib.actions.diary.DELETE_VIEWING_URL) – 
- [**LETTERBOXD_ORIGIN**](#lboxdlib.actions.diary.LETTERBOXD_ORIGIN) – 
- [**T**](#lboxdlib.actions.diary.T) – 
- [**UNSET**](#lboxdlib.actions.diary.UNSET) – 
- [**UPDATE_LOG_ENTRY_URL**](#lboxdlib.actions.diary.UPDATE_LOG_ENTRY_URL) – 

##### `lboxdlib.actions.diary.CREATE_LOG_ENTRY_URL`

```python
CREATE_LOG_ENTRY_URL = f'{LETTERBOXD_ORIGIN}/api/v0/production-log-entries'
```

##### `lboxdlib.actions.diary.DELETE_VIEWING_URL`

```python
DELETE_VIEWING_URL = f'{LETTERBOXD_ORIGIN}/s/viewing'
```

##### `lboxdlib.actions.diary.DiaryEntryResult`

```python
DiaryEntryResult(entry_id, url, payload, response, viewing_id=None)
```

Result wrapper for created/updated diary entries.

<details class="entry_id" open markdown="1">
<summary>entry_id</summary>

Short API log-entry id returned as ``response["logEntry"]["id"]``.
Used by PATCH /api/v0/production-log-entry/{entry_id}.

</details>

<details class="viewing_id" open markdown="1">
<summary>viewing_id</summary>

Numeric legacy/internal viewing id.
Used by POST /s/viewing:{viewing_id}/delete.
Usually extracted lazily from the public review URL.

</details>

**Attributes:**

- [**entry_id**](#lboxdlib.actions.diary.DiaryEntryResult.entry_id) (<code>[str](#str)</code>) – 
- [**payload**](#lboxdlib.actions.diary.DiaryEntryResult.payload) (<code>[dict](#dict)[[str](#str), [Any](#typing.Any)]</code>) – 
- [**response**](#lboxdlib.actions.diary.DiaryEntryResult.response) (<code>[dict](#dict)[[str](#str), [Any](#typing.Any)]</code>) – 
- [**url**](#lboxdlib.actions.diary.DiaryEntryResult.url) (<code>[str](#str) | None</code>) – 
- [**viewing_id**](#lboxdlib.actions.diary.DiaryEntryResult.viewing_id) (<code>[int](#int) | None</code>) – 

###### `lboxdlib.actions.diary.DiaryEntryResult.entry_id`

```python
entry_id: str
```

###### `lboxdlib.actions.diary.DiaryEntryResult.payload`

```python
payload: dict[str, Any]
```

###### `lboxdlib.actions.diary.DiaryEntryResult.response`

```python
response: dict[str, Any]
```

###### `lboxdlib.actions.diary.DiaryEntryResult.url`

```python
url: str | None
```

###### `lboxdlib.actions.diary.DiaryEntryResult.viewing_id`

```python
viewing_id: int | None = None
```

##### `lboxdlib.actions.diary.HasLid`

Bases: <code>[Protocol](#typing.Protocol)</code>

Minimal FilmSummary-like shape needed by this module.

**Attributes:**

- [**lid**](#lboxdlib.actions.diary.HasLid.lid) (<code>[str](#str)</code>) – 

###### `lboxdlib.actions.diary.HasLid.lid`

```python
lid: str
```

##### `lboxdlib.actions.diary.LETTERBOXD_ORIGIN`

```python
LETTERBOXD_ORIGIN = 'https://letterboxd.com'
```

##### `lboxdlib.actions.diary.T`

```python
T = TypeVar('T')
```

##### `lboxdlib.actions.diary.UNSET`

```python
UNSET = _Unset()
```

##### `lboxdlib.actions.diary.UPDATE_LOG_ENTRY_URL`

```python
UPDATE_LOG_ENTRY_URL = f'{LETTERBOXD_ORIGIN}/api/v0/production-log-entry'
```

##### `lboxdlib.actions.diary.build_create_diary_payload`

```python
build_create_diary_payload(film_or_production_id, *, rating=None, review_text=None, tags=None, viewing_date=None, rewatch=False, like=False, contains_spoilers=False)
```

Build the proven CREATE payload.

<details class="minimal-useful-payload" open markdown="1">
<summary>Minimal useful payload</summary>

{
    "productionId": "MDJY",
    "diaryDetails": {"diaryDate": "YYYY-MM-DD", "rewatch": False},
    "tags": [],
    "like": False,
    "rating": 3,
}

</details>

<details class="when-review_text-is-present" open markdown="1">
<summary>When review_text is present</summary>

"review": {"text": review_text, "containsSpoilers": bool}

</details>

##### `lboxdlib.actions.diary.build_update_diary_payload`

```python
build_update_diary_payload(entry=None, *, base_payload=None, rating=UNSET, review_text=UNSET, tags=UNSET, viewing_date=UNSET, rewatch=UNSET, like=UNSET, contains_spoilers=UNSET, privacy_policy=UNSET)
```

Build the proven UPDATE payload.

Observed PATCH traffic sent the full editable state, not a sparse patch.
This builder therefore starts from a known base payload and applies changes.

<details class="preferred" open markdown="1">
<summary>Preferred</summary>

build_update_diary_payload(entry, review_text="New text")

</details>

<details class="if-no-diaryentryresult-is-available" open markdown="1">
<summary>If no DiaryEntryResult is available</summary>

build_update_diary_payload(base_payload=existing_payload, like=True)

</details>

##### `lboxdlib.actions.diary.delete_diary_entry`

```python
delete_diary_entry(session, entry, *, referer='https://letterboxd.com/')
```

Delete a Letterboxd diary/review entry.

<details class="preferred" open markdown="1">
<summary>Preferred</summary>

delete_diary_entry(session, created_or_updated_result)

</details>

<details class="also-valid" open markdown="1">
<summary>Also valid</summary>

delete_diary_entry(session, 1358500807)
delete_diary_entry(session, "viewing:1358500807")

</details>

<details class="not-valid" open markdown="1">
<summary>Not valid</summary>

delete_diary_entry(session, "ePmttr")

</details>

<details class="route" open markdown="1">
<summary>Route</summary>

POST /s/viewing:{viewing_id}/delete

</details>

<details class="success-signal" open markdown="1">
<summary>Success signal</summary>

302 redirect to a diary page.

</details>

##### `lboxdlib.actions.diary.extract_viewing_id_from_html`

```python
extract_viewing_id_from_html(html)
```

Extract the numeric viewing id from a Letterboxd diary/review page DOM.

<details class="proven-dom-examples" open markdown="1">
<summary>Proven DOM examples</summary>

data-object-id="viewing:1358500807"
/ajax/viewing:1358500807/comments/
/s/report/viewing:1358500807/
sharing-toggle-body-viewing-1358500807

</details>

##### `lboxdlib.actions.diary.get_viewing_id_from_review_url`

```python
get_viewing_id_from_review_url(session, review_url)
```

Fetch a Letterboxd diary/review URL and extract its numeric viewing id.

##### `lboxdlib.actions.diary.save_diary_entry`

```python
save_diary_entry(session, film_or_production_id, *, rating=None, review_text=None, tags=None, viewing_date=None, rewatch=False, like=False, contains_spoilers=False, hydrate_viewing_id=False)
```

Create a Letterboxd diary entry.

**Examples:**

created = save_diary_entry(session, film, rating=3)

created = save_diary_entry(
    session,
    film.lid,
    rating=3,
    review_text="This is my review.",
    tags=["sample", "tag with spaces"],
    contains_spoilers=False,
)

**Returns:**

- <code>[DiaryEntryResult](#lboxdlib.actions.diary.DiaryEntryResult)</code> – DiaryEntryResult, where:
result.entry_id is the API id for later PATCH updates.
result.url is the public review/diary URL.
result.viewing_id is optionally hydrated for deletion.

##### `lboxdlib.actions.diary.update_diary_entry`

```python
update_diary_entry(session, entry, *, base_payload=None, rating=UNSET, review_text=UNSET, tags=UNSET, viewing_date=UNSET, rewatch=UNSET, like=UNSET, contains_spoilers=UNSET, privacy_policy=UNSET, referer='https://letterboxd.com/films/')
```

Update an existing Letterboxd diary entry.

<details class="preferred" open markdown="1">
<summary>Preferred</summary>

updated = update_diary_entry(
    session,
    created,
    review_text="Updated review.",
    like=True,
)

</details>

<details class="raw-entry-id-path" open markdown="1">
<summary>Raw entry-id path</summary>

updated = update_diary_entry(
    session,
    "ePmttr",
    base_payload=created.payload,
    like=True,
)

</details>

<details class="important" open markdown="1">
<summary>Important</summary>

entry_id is the API log-entry id, not the numeric viewing id.

</details>

#### `lboxdlib.actions.edit_comment`

```python
edit_comment(session, comment_id, comment)
```

Replace the text of an existing Letterboxd review comment.

Letterboxd's observed browser request uses POST rather than PATCH for this
mutation.

**Parameters:**

- **session** (<code>[Any](#typing.Any)</code>) – 
Caller-supplied authenticated curl_cffi Session or compatible
LBoxdSession wrapper.
- **comment_id** (<code>[int](#int) | [str](#str)</code>) – 
Numeric id from the ``viewingComment:{comment_id}`` identifier.
- **comment** (<code>[str](#str)</code>) – 
Replacement comment text.

**Returns:**

- <code>[dict](#dict)[[str](#str), [Any](#typing.Any)]</code> – Letterboxd's decoded JSON response unchanged.

#### `lboxdlib.actions.export_user_data`

```python
export_user_data(session, destination='.', *, overwrite=False)
```

Download the authenticated user's Letterboxd data export ZIP.

**Parameters:**

- **session** (<code>[LBoxdSession](#lboxdlib.auth.LBoxdSession)</code>) – 
Authenticated LBoxdSession.
- **destination** (<code>[str](#str) | [Path](#pathlib.Path)</code>) – 
Directory in which to save the server-provided filename, or an
explicit .zip path.
- **overwrite** (<code>[bool](#bool)</code>) – 
Whether an existing destination file may be replaced.

**Returns:**

- <code>[ExportUserDataResult](#lboxdlib.actions.settings.ExportUserDataResult)</code> – Information about the downloaded export.

#### `lboxdlib.actions.follow_user`

```python
follow_user(session, target, **kwargs)
```

Follow one member.

#### `lboxdlib.actions.follow_users`

```python
follow_users(session, users, *, following=True, stop_after=-1, retry_attempts=3, retry_backoff_seconds=2.0, timeout=None)
```

Apply a state to multiple members, collecting results and exceptions.

``stop_after`` limits returned results, including responses that report an
unsuccessful action. Exceptions are collected separately and do not count
toward this limit. -1 means no limit.

#### `lboxdlib.actions.follows`

Letterboxd follow and unfollow requests.

The functions accept a member slug, a profile URL/path, or an object with
``slug`` and/or ``url`` attributes. They require an authenticated session.

**Classes:**

- [**FollowFailure**](#lboxdlib.actions.follows.FollowFailure) – 
- [**FollowResult**](#lboxdlib.actions.follows.FollowResult) – 
- [**FollowableUser**](#lboxdlib.actions.follows.FollowableUser) – 

**Functions:**

- [**follow_user**](#lboxdlib.actions.follows.follow_user) – Follow one member.
- [**follow_users**](#lboxdlib.actions.follows.follow_users) – Apply a state to multiple members, collecting results and exceptions.
- [**resolve_followable_user**](#lboxdlib.actions.follows.resolve_followable_user) – Get the slug and profile URL from a string or user-like object.
- [**set_following**](#lboxdlib.actions.follows.set_following) – Request a follow state and return Letterboxd's response as a FollowResult.
- [**unfollow_user**](#lboxdlib.actions.follows.unfollow_user) – Unfollow one member.
- [**unfollow_users**](#lboxdlib.actions.follows.unfollow_users) – Unfollow an explicit list of members.

**Attributes:**

- [**FollowAction**](#lboxdlib.actions.follows.FollowAction) – 
- [**FollowTarget**](#lboxdlib.actions.follows.FollowTarget) – 
- [**batch_follow_users**](#lboxdlib.actions.follows.batch_follow_users) – 
- [**batch_unfollow_members**](#lboxdlib.actions.follows.batch_unfollow_members) – 
- [**batch_unfollow_users**](#lboxdlib.actions.follows.batch_unfollow_users) – 
- [**ensure_following**](#lboxdlib.actions.follows.ensure_following) – 
- [**ensure_not_following**](#lboxdlib.actions.follows.ensure_not_following) – 
- [**follow_member**](#lboxdlib.actions.follows.follow_member) – 
- [**toggle_follow_state**](#lboxdlib.actions.follows.toggle_follow_state) – 
- [**unfollow_member**](#lboxdlib.actions.follows.unfollow_member) – 
- [**unfollow_members**](#lboxdlib.actions.follows.unfollow_members) – 

##### `lboxdlib.actions.follows.FollowAction`

```python
FollowAction = Literal['follow', 'unfollow']
```

##### `lboxdlib.actions.follows.FollowFailure`

```python
FollowFailure(member_slug, action, error, target=None)
```

**Attributes:**

- [**action**](#lboxdlib.actions.follows.FollowFailure.action) (<code>[FollowAction](#lboxdlib.actions.follows.FollowAction)</code>) – 
- [**error**](#lboxdlib.actions.follows.FollowFailure.error) (<code>[str](#str)</code>) – 
- [**member_slug**](#lboxdlib.actions.follows.FollowFailure.member_slug) (<code>[str](#str) | None</code>) – 
- [**target**](#lboxdlib.actions.follows.FollowFailure.target) (<code>[str](#str) | None</code>) – 

###### `lboxdlib.actions.follows.FollowFailure.action`

```python
action: FollowAction
```

###### `lboxdlib.actions.follows.FollowFailure.error`

```python
error: str
```

###### `lboxdlib.actions.follows.FollowFailure.member_slug`

```python
member_slug: str | None
```

###### `lboxdlib.actions.follows.FollowFailure.target`

```python
target: str | None = None
```

##### `lboxdlib.actions.follows.FollowResult`

```python
FollowResult(member_slug, action, changed, desired_state, following, message=None, error_codes=list(), error_fields=list(), csrf=None, raw=None)
```

**Attributes:**

- [**action**](#lboxdlib.actions.follows.FollowResult.action) (<code>[FollowAction](#lboxdlib.actions.follows.FollowAction)</code>) – 
- [**changed**](#lboxdlib.actions.follows.FollowResult.changed) (<code>[bool](#bool)</code>) – 
- [**csrf**](#lboxdlib.actions.follows.FollowResult.csrf) (<code>[str](#str) | None</code>) – 
- [**desired_state**](#lboxdlib.actions.follows.FollowResult.desired_state) (<code>[bool](#bool)</code>) – 
- [**error_codes**](#lboxdlib.actions.follows.FollowResult.error_codes) (<code>[list](#list)[[str](#str)]</code>) – 
- [**error_fields**](#lboxdlib.actions.follows.FollowResult.error_fields) (<code>[list](#list)[[str](#str)]</code>) – 
- [**following**](#lboxdlib.actions.follows.FollowResult.following) (<code>[bool](#bool)</code>) – 
- [**member_slug**](#lboxdlib.actions.follows.FollowResult.member_slug) (<code>[str](#str)</code>) – 
- [**message**](#lboxdlib.actions.follows.FollowResult.message) (<code>[str](#str) | None</code>) – 
- [**raw**](#lboxdlib.actions.follows.FollowResult.raw) (<code>[dict](#dict)[[str](#str), [Any](#typing.Any)] | None</code>) – 

###### `lboxdlib.actions.follows.FollowResult.action`

```python
action: FollowAction
```

###### `lboxdlib.actions.follows.FollowResult.changed`

```python
changed: bool
```

###### `lboxdlib.actions.follows.FollowResult.csrf`

```python
csrf: str | None = None
```

###### `lboxdlib.actions.follows.FollowResult.desired_state`

```python
desired_state: bool
```

###### `lboxdlib.actions.follows.FollowResult.error_codes`

```python
error_codes: list[str] = field(default_factory=list)
```

###### `lboxdlib.actions.follows.FollowResult.error_fields`

```python
error_fields: list[str] = field(default_factory=list)
```

###### `lboxdlib.actions.follows.FollowResult.following`

```python
following: bool
```

###### `lboxdlib.actions.follows.FollowResult.member_slug`

```python
member_slug: str
```

###### `lboxdlib.actions.follows.FollowResult.message`

```python
message: str | None = None
```

###### `lboxdlib.actions.follows.FollowResult.raw`

```python
raw: dict[str, Any] | None = None
```

##### `lboxdlib.actions.follows.FollowTarget`

```python
FollowTarget = str | HasUserIdentity
```

##### `lboxdlib.actions.follows.FollowableUser`

```python
FollowableUser(slug, url)
```

**Attributes:**

- [**slug**](#lboxdlib.actions.follows.FollowableUser.slug) (<code>[str](#str)</code>) – 
- [**url**](#lboxdlib.actions.follows.FollowableUser.url) (<code>[str](#str)</code>) – 

###### `lboxdlib.actions.follows.FollowableUser.slug`

```python
slug: str
```

###### `lboxdlib.actions.follows.FollowableUser.url`

```python
url: str
```

##### `lboxdlib.actions.follows.batch_follow_users`

```python
batch_follow_users = follow_users
```

##### `lboxdlib.actions.follows.batch_unfollow_members`

```python
batch_unfollow_members = unfollow_users
```

##### `lboxdlib.actions.follows.batch_unfollow_users`

```python
batch_unfollow_users = unfollow_users
```

##### `lboxdlib.actions.follows.ensure_following`

```python
ensure_following = follow_user
```

##### `lboxdlib.actions.follows.ensure_not_following`

```python
ensure_not_following = unfollow_user
```

##### `lboxdlib.actions.follows.follow_member`

```python
follow_member = follow_user
```

##### `lboxdlib.actions.follows.follow_user`

```python
follow_user(session, target, **kwargs)
```

Follow one member.

##### `lboxdlib.actions.follows.follow_users`

```python
follow_users(session, users, *, following=True, stop_after=-1, retry_attempts=3, retry_backoff_seconds=2.0, timeout=None)
```

Apply a state to multiple members, collecting results and exceptions.

``stop_after`` limits returned results, including responses that report an
unsuccessful action. Exceptions are collected separately and do not count
toward this limit. -1 means no limit.

##### `lboxdlib.actions.follows.resolve_followable_user`

```python
resolve_followable_user(target)
```

Get the slug and profile URL from a string or user-like object.

##### `lboxdlib.actions.follows.set_following`

```python
set_following(session, target, following, *, retry_attempts=3, retry_backoff_seconds=2.0, timeout=None)
```

Request a follow state and return Letterboxd's response as a FollowResult.

``desired_state`` says whether the response indicates the requested state
was achieved or was already in place. ``following`` is the requested
state; it is not a separate check of the current state.

##### `lboxdlib.actions.follows.toggle_follow_state`

```python
toggle_follow_state = set_following
```

##### `lboxdlib.actions.follows.unfollow_member`

```python
unfollow_member = unfollow_user
```

##### `lboxdlib.actions.follows.unfollow_members`

```python
unfollow_members = unfollow_users
```

##### `lboxdlib.actions.follows.unfollow_user`

```python
unfollow_user(session, target, **kwargs)
```

Unfollow one member.

##### `lboxdlib.actions.follows.unfollow_users`

```python
unfollow_users(session, users, *, stop_after=-1, retry_attempts=3, retry_backoff_seconds=2.0, timeout=None)
```

Unfollow an explicit list of members.

#### `lboxdlib.actions.get_media_picker`

```python
get_media_picker(session, film_slug, media_type, *, object_id='', film_numeric_id=None)
```

#### `lboxdlib.actions.get_metadata`

```python
get_metadata(session, film_ids)
```

Batch fetch watched + watchlisted state.

**Returns:**

- <code>[Dict](#typing.Dict)[[int](#int), [Dict](#typing.Dict)[[str](#str), [bool](#bool)]]</code> – {
1324074: {
    "watched": True,
    "watchlisted": False,
}
- <code>[Dict](#typing.Dict)[[int](#int), [Dict](#typing.Dict)[[str](#str), [bool](#bool)]]</code> – }

#### `lboxdlib.actions.get_review_like_states`

```python
get_review_like_states(session, targets, *, referer=f'{LETTERBOXD_ORIGIN}/activity/', batch_size=100)
```

Return the signed-in viewer's current like state for review viewings.

Letterboxd's metadata endpoint returns only the requested ``viewing:<id>``
values currently liked by the signed-in user. Every requested value absent
from that list is therefore ``False``.

The returned mapping always uses canonical ``viewing:<id>`` keys.

#### `lboxdlib.actions.get_watched_status`

```python
get_watched_status(session, film_ids)
```

Batch watched-only convenience wrapper.

#### `lboxdlib.actions.get_watchlist_status`

```python
get_watchlist_status(session, film_ids)
```

Batch watchlist-only convenience wrapper.

#### `lboxdlib.actions.like_review`

```python
like_review(*args, **kwargs)
```

Like a review, promoting a reported rate limit to ``RateLimitError``.

#### `lboxdlib.actions.likes`

Letterboxd like-state helpers for review/diary viewings.

Proven traffic covered here:

LIKE / UNLIKE REVIEW:
    POST https://letterboxd.com/s/viewing:{viewing_id}/like/

<details class="payload" open markdown="1">
<summary>Payload</summary>

liked=true&__csrf={csrf}
liked=false&__csrf={csrf}

</details>

<details class="response-shape" open markdown="1">
<summary>Response shape</summary>

{
    "result": true,
    "csrf": "...",
    "count": 1,
    "liked": true,
    "likeable": {
        "typeName": "viewing",
        "id": 1358506798,
        "boxdItCode": "ePnyLH"
    }
}

</details>

<details class="review-like-state-lookup" open markdown="1">
<summary>REVIEW LIKE-STATE LOOKUP</summary>

POST https://letterboxd.com/ajax/letterboxd-metadata/

Repeated payload field:
    likeables=viewing:{viewing_id}

The response's ``liked`` list contains the requested viewing identifiers
already liked by the signed-in user.

</details>

<details class="notes" open markdown="1">
<summary>Notes</summary>

- This module is for reading and changing review/diary viewing like state.
- It uses the numeric viewing id, e.g. 1358506798.
- It does not use the API log-entry id, e.g. "ePmttr".
- If given a review URL or object with .url, this module can fetch the page
  and extract the numeric viewing id from the DOM.

</details>

**Classes:**

- [**HasUrl**](#lboxdlib.actions.likes.HasUrl) – 
- [**HasViewingId**](#lboxdlib.actions.likes.HasViewingId) – 
- [**LikeStateResult**](#lboxdlib.actions.likes.LikeStateResult) – Normalized result from setting a review/viewing like state.
- [**RateLimitError**](#lboxdlib.actions.likes.RateLimitError) – Letterboxd refused an action because its rate limit was reached.
- [**ReviewLikeStateHydrationError**](#lboxdlib.actions.likes.ReviewLikeStateHydrationError) – Raised when Letterboxd review liked-state metadata is invalid.

**Functions:**

- [**extract_viewing_id_from_html**](#lboxdlib.actions.likes.extract_viewing_id_from_html) – Extract the numeric viewing id from a Letterboxd review/diary page DOM.
- [**extract_viewing_id_from_text**](#lboxdlib.actions.likes.extract_viewing_id_from_text) – Extract a viewing id from a string, if the string directly contains one.
- [**get_review_like_states**](#lboxdlib.actions.likes.get_review_like_states) – Return the signed-in viewer's current like state for review viewings.
- [**get_viewing_id_from_review_url**](#lboxdlib.actions.likes.get_viewing_id_from_review_url) – Fetch a Letterboxd review/diary URL and extract its numeric viewing id.
- [**is_rate_limit_error**](#lboxdlib.actions.likes.is_rate_limit_error) – Return whether *exc* represents a confirmed Letterboxd rate limit.
- [**like_review**](#lboxdlib.actions.likes.like_review) – Like a review, promoting a reported rate limit to ``RateLimitError``.
- [**parse_like_state_response**](#lboxdlib.actions.likes.parse_like_state_response) – Normalize and validate the Letterboxd like response.
- [**resolve_viewing_id**](#lboxdlib.actions.likes.resolve_viewing_id) – Resolve a like target into a numeric Letterboxd viewing id.
- [**review_rating_filter_reason**](#lboxdlib.actions.likes.review_rating_filter_reason) – Return why a review fails an inclusive rating filter, or ``None``.
- [**set_review_like_state**](#lboxdlib.actions.likes.set_review_like_state) – Set the like state for a Letterboxd review/diary viewing.
- [**unlike_review**](#lboxdlib.actions.likes.unlike_review) – Unlike a Letterboxd review/diary viewing.
- [**validate_review_rating_bounds**](#lboxdlib.actions.likes.validate_review_rating_bounds) – Validate inclusive Letterboxd review-rating bounds.

**Attributes:**

- [**LETTERBOXD_ORIGIN**](#lboxdlib.actions.likes.LETTERBOXD_ORIGIN) – 
- [**LikeTarget**](#lboxdlib.actions.likes.LikeTarget) – 
- [**METADATA_ENDPOINT**](#lboxdlib.actions.likes.METADATA_ENDPOINT) – 
- [**RATE_LIMIT_ERROR_CODES**](#lboxdlib.actions.likes.RATE_LIMIT_ERROR_CODES) – 
- [**RATE_LIMIT_MESSAGE_MARKERS**](#lboxdlib.actions.likes.RATE_LIMIT_MESSAGE_MARKERS) – 
- [**VIEWING_ACTION_URL**](#lboxdlib.actions.likes.VIEWING_ACTION_URL) – 
- [**like**](#lboxdlib.actions.likes.like) – 
- [**set_like_state**](#lboxdlib.actions.likes.set_like_state) – 
- [**unlike**](#lboxdlib.actions.likes.unlike) – 

##### `lboxdlib.actions.likes.HasUrl`

Bases: <code>[Protocol](#typing.Protocol)</code>

**Attributes:**

- [**url**](#lboxdlib.actions.likes.HasUrl.url) (<code>[str](#str) | None</code>) – 

###### `lboxdlib.actions.likes.HasUrl.url`

```python
url: str | None
```

##### `lboxdlib.actions.likes.HasViewingId`

Bases: <code>[Protocol](#typing.Protocol)</code>

**Attributes:**

- [**viewing_id**](#lboxdlib.actions.likes.HasViewingId.viewing_id) (<code>[int](#int) | None</code>) – 

###### `lboxdlib.actions.likes.HasViewingId.viewing_id`

```python
viewing_id: int | None
```

##### `lboxdlib.actions.likes.LETTERBOXD_ORIGIN`

```python
LETTERBOXD_ORIGIN = 'https://letterboxd.com'
```

##### `lboxdlib.actions.likes.LikeStateResult`

```python
LikeStateResult(result, liked, count, likeable_type, likeable_id, boxd_it_code, response, attempted=True, changed=None, reason=None, rating=None)
```

Normalized result from setting a review/viewing like state.

**Attributes:**

- [**attempted**](#lboxdlib.actions.likes.LikeStateResult.attempted) (<code>[bool](#bool)</code>) – 
- [**boxd_it_code**](#lboxdlib.actions.likes.LikeStateResult.boxd_it_code) (<code>[str](#str) | None</code>) – 
- [**changed**](#lboxdlib.actions.likes.LikeStateResult.changed) (<code>[bool](#bool) | None</code>) – 
- [**count**](#lboxdlib.actions.likes.LikeStateResult.count) (<code>[int](#int) | None</code>) – 
- [**likeable_id**](#lboxdlib.actions.likes.LikeStateResult.likeable_id) (<code>[int](#int) | None</code>) – 
- [**likeable_type**](#lboxdlib.actions.likes.LikeStateResult.likeable_type) (<code>[str](#str) | None</code>) – 
- [**liked**](#lboxdlib.actions.likes.LikeStateResult.liked) (<code>[bool](#bool)</code>) – 
- [**rating**](#lboxdlib.actions.likes.LikeStateResult.rating) (<code>[float](#float) | None</code>) – 
- [**reason**](#lboxdlib.actions.likes.LikeStateResult.reason) (<code>[str](#str) | None</code>) – 
- [**response**](#lboxdlib.actions.likes.LikeStateResult.response) (<code>[dict](#dict)[[str](#str), [Any](#typing.Any)]</code>) – 
- [**result**](#lboxdlib.actions.likes.LikeStateResult.result) (<code>[bool](#bool)</code>) – 

###### `lboxdlib.actions.likes.LikeStateResult.attempted`

```python
attempted: bool = True
```

###### `lboxdlib.actions.likes.LikeStateResult.boxd_it_code`

```python
boxd_it_code: str | None
```

###### `lboxdlib.actions.likes.LikeStateResult.changed`

```python
changed: bool | None = None
```

###### `lboxdlib.actions.likes.LikeStateResult.count`

```python
count: int | None
```

###### `lboxdlib.actions.likes.LikeStateResult.likeable_id`

```python
likeable_id: int | None
```

###### `lboxdlib.actions.likes.LikeStateResult.likeable_type`

```python
likeable_type: str | None
```

###### `lboxdlib.actions.likes.LikeStateResult.liked`

```python
liked: bool
```

###### `lboxdlib.actions.likes.LikeStateResult.rating`

```python
rating: float | None = None
```

###### `lboxdlib.actions.likes.LikeStateResult.reason`

```python
reason: str | None = None
```

###### `lboxdlib.actions.likes.LikeStateResult.response`

```python
response: dict[str, Any]
```

###### `lboxdlib.actions.likes.LikeStateResult.result`

```python
result: bool
```

##### `lboxdlib.actions.likes.LikeTarget`

```python
LikeTarget = int | str | HasViewingId | HasUrl
```

##### `lboxdlib.actions.likes.METADATA_ENDPOINT`

```python
METADATA_ENDPOINT = f'{LETTERBOXD_ORIGIN}/ajax/letterboxd-metadata/'
```

##### `lboxdlib.actions.likes.RATE_LIMIT_ERROR_CODES`

```python
RATE_LIMIT_ERROR_CODES = frozenset({'error.rate.limit', 'rate_limit', 'rate.limit', 'ratelimit'})
```

##### `lboxdlib.actions.likes.RATE_LIMIT_MESSAGE_MARKERS`

```python
RATE_LIMIT_MESSAGE_MARKERS = ('too many recent review likes', 'too many requests', '429 client error', 'http 429', 'status code: 429', 'response code 429', 'rate limit', 'rate-limit', 'rate limited', 'ratelimited')
```

##### `lboxdlib.actions.likes.RateLimitError`

Bases: <code>[RuntimeError](#RuntimeError)</code>

Letterboxd refused an action because its rate limit was reached.

##### `lboxdlib.actions.likes.ReviewLikeStateHydrationError`

Bases: <code>[RuntimeError](#RuntimeError)</code>

Raised when Letterboxd review liked-state metadata is invalid.

##### `lboxdlib.actions.likes.VIEWING_ACTION_URL`

```python
VIEWING_ACTION_URL = f'{LETTERBOXD_ORIGIN}/s/viewing'
```

##### `lboxdlib.actions.likes.extract_viewing_id_from_html`

```python
extract_viewing_id_from_html(html)
```

Extract the numeric viewing id from a Letterboxd review/diary page DOM.

<details class="proven-dom-examples" open markdown="1">
<summary>Proven DOM examples</summary>

data-object-id="viewing:1358500807"
/ajax/viewing:1358500807/comments/
/s/report/viewing:1358500807/
sharing-toggle-body-viewing-1358500807

</details>

##### `lboxdlib.actions.likes.extract_viewing_id_from_text`

```python
extract_viewing_id_from_text(value)
```

Extract a viewing id from a string, if the string directly contains one.

<details class="accepts" open markdown="1">
<summary>Accepts</summary>

"1358506798"
"viewing:1358506798"
"/viewing/1358506798/json/"
"... viewing:1358506798 ..."

</details>

##### `lboxdlib.actions.likes.get_review_like_states`

```python
get_review_like_states(session, targets, *, referer=f'{LETTERBOXD_ORIGIN}/activity/', batch_size=100)
```

Return the signed-in viewer's current like state for review viewings.

Letterboxd's metadata endpoint returns only the requested ``viewing:<id>``
values currently liked by the signed-in user. Every requested value absent
from that list is therefore ``False``.

The returned mapping always uses canonical ``viewing:<id>`` keys.

##### `lboxdlib.actions.likes.get_viewing_id_from_review_url`

```python
get_viewing_id_from_review_url(session, review_url)
```

Fetch a Letterboxd review/diary URL and extract its numeric viewing id.

##### `lboxdlib.actions.likes.is_rate_limit_error`

```python
is_rate_limit_error(exc)
```

Return whether *exc* represents a confirmed Letterboxd rate limit.

Detection deliberately includes both HTTP 429 and Letterboxd's application
response (``error.rate.limit``), because the latter commonly arrives with a
non-error HTTP status and is exposed by ``like_state`` as ``RuntimeError``.

##### `lboxdlib.actions.likes.like`

```python
like = like_review
```

##### `lboxdlib.actions.likes.like_review`

```python
like_review(*args, **kwargs)
```

Like a review, promoting a reported rate limit to ``RateLimitError``.

##### `lboxdlib.actions.likes.parse_like_state_response`

```python
parse_like_state_response(data, *, expected_liked=None)
```

Normalize and validate the Letterboxd like response.

##### `lboxdlib.actions.likes.resolve_viewing_id`

```python
resolve_viewing_id(session, target)
```

Resolve a like target into a numeric Letterboxd viewing id.

<details class="accepts" open markdown="1">
<summary>Accepts</summary>

1358506798
"1358506798"
"viewing:1358506798"
"https://letterboxd.com/user/film/slug/..."
an object with .viewing_id
an object with .url

</details>

<details class="rejects" open markdown="1">
<summary>Rejects</summary>

"ePmttr"  # API log-entry id, not numeric viewing id.

</details>

##### `lboxdlib.actions.likes.review_rating_filter_reason`

```python
review_rating_filter_reason(rating, *, min_rating, max_rating, rating_known=True)
```

Return why a review fails an inclusive rating filter, or ``None``.

When neither bound is active, unrated or unavailable ratings are allowed.

##### `lboxdlib.actions.likes.set_like_state`

```python
set_like_state = set_review_like_state
```

##### `lboxdlib.actions.likes.set_review_like_state`

```python
set_review_like_state(session, target, liked, *, referer='https://letterboxd.com/activity/')
```

Set the like state for a Letterboxd review/diary viewing.

This is a desired-state setter, not a blind toggle.

**Examples:**

set_review_like_state(session, 1358506798, True)
set_review_like_state(session, "viewing:1358506798", False)
set_review_like_state(session, review_url, True)
set_review_like_state(session, diary_entry_result, False)

<details class="proven-route" open markdown="1">
<summary>Proven route</summary>

POST /s/viewing:{viewing_id}/like/

</details>

<details class="proven-payload" open markdown="1">
<summary>Proven payload</summary>

liked=true&__csrf={csrf}
liked=false&__csrf={csrf}

</details>

##### `lboxdlib.actions.likes.unlike`

```python
unlike = unlike_review
```

##### `lboxdlib.actions.likes.unlike_review`

```python
unlike_review(session, target, *, referer='https://letterboxd.com/activity/')
```

Unlike a Letterboxd review/diary viewing.

##### `lboxdlib.actions.likes.validate_review_rating_bounds`

```python
validate_review_rating_bounds(min_rating, max_rating)
```

Validate inclusive Letterboxd review-rating bounds.

Bounds must be half-star values from 0.5 through 5.0. ``None`` means the
corresponding side is unrestricted.

#### `lboxdlib.actions.post_comment`

```python
post_comment(session, viewing_id, comment)
```

Post a comment to a Letterboxd review/viewing.

**Parameters:**

- **session** (<code>[Any](#typing.Any)</code>) – 
Caller-supplied authenticated curl_cffi Session or compatible
LBoxdSession wrapper.
- **viewing_id** (<code>[int](#int) | [str](#str)</code>) – 
Numeric Letterboxd viewing id used by the review comment endpoint.
- **comment** (<code>[str](#str)</code>) – 
Comment text to submit.

**Returns:**

- <code>[dict](#dict)[[str](#str), [Any](#typing.Any)]</code> – Letterboxd's decoded JSON response unchanged.

#### `lboxdlib.actions.rate_by_lid`

```python
rate_by_lid(session, lids, rating, delay=0.75, dry_run=False)
```

PATCH Letterboxd ratings for a list of Letterboxd film lids.

**Parameters:**

- **lids** (<code>[list](#list)[[str](#str)]</code>) – list[str], e.g. ["1NTU", "2auI", "1w9q"]
- **rating** (<code>[float](#float)</code>) – float, e.g. 0.5, 1.0, 4.5, 5.0
- **delay** (<code>[float](#float)</code>) – seconds to wait between requests
- **dry_run** (<code>[bool](#bool)</code>) – if True, print what would be sent without sending

**Returns:**

- <code>[list](#list)[[dict](#dict)]</code> – list[dict] result records

#### `lboxdlib.actions.ratings`

**Functions:**

- [**rate_by_lid**](#lboxdlib.actions.ratings.rate_by_lid) – PATCH Letterboxd ratings for a list of Letterboxd film lids.

##### `lboxdlib.actions.ratings.rate_by_lid`

```python
rate_by_lid(session, lids, rating, delay=0.75, dry_run=False)
```

PATCH Letterboxd ratings for a list of Letterboxd film lids.

**Parameters:**

- **lids** (<code>[list](#list)[[str](#str)]</code>) – list[str], e.g. ["1NTU", "2auI", "1w9q"]
- **rating** (<code>[float](#float)</code>) – float, e.g. 0.5, 1.0, 4.5, 5.0
- **delay** (<code>[float](#float)</code>) – seconds to wait between requests
- **dry_run** (<code>[bool](#bool)</code>) – if True, print what would be sent without sending

**Returns:**

- <code>[list](#list)[[dict](#dict)]</code> – list[dict] result records

#### `lboxdlib.actions.remove_from_watchlist`

```python
remove_from_watchlist(session, lid, slug=None)
```

Remove a film from the user's watchlist.

#### `lboxdlib.actions.resolve_followable_user`

```python
resolve_followable_user(target)
```

Get the slug and profile URL from a string or user-like object.

#### `lboxdlib.actions.resolve_posteritati_image`

```python
resolve_posteritati_image(session, posteritati_id)
```

Resolve a Letterboxd Posteritati posterId to the actual Posteritati CDN image.

<details class="important" open markdown="1">
<summary>Important</summary>

The CDN image path is not safely derivable from the public posterId.
Fetch the Posteritati page and parse the <img> instead.

</details>

<details class="looks-for" open markdown="1">
<summary>Looks for</summary>

<img alt="Full screen image of product" src="https://cdn.posteritati.com/posters/...">

</details>

with fallbacks for other cdn.posteritati.com poster images.

#### `lboxdlib.actions.save_diary_entry`

```python
save_diary_entry(session, film_or_production_id, *, rating=None, review_text=None, tags=None, viewing_date=None, rewatch=False, like=False, contains_spoilers=False, hydrate_viewing_id=False)
```

Create a Letterboxd diary entry.

**Examples:**

created = save_diary_entry(session, film, rating=3)

created = save_diary_entry(
    session,
    film.lid,
    rating=3,
    review_text="This is my review.",
    tags=["sample", "tag with spaces"],
    contains_spoilers=False,
)

**Returns:**

- <code>[DiaryEntryResult](#lboxdlib.actions.diary.DiaryEntryResult)</code> – DiaryEntryResult, where:
result.entry_id is the API id for later PATCH updates.
result.url is the public review/diary URL.
result.viewing_id is optionally hydrated for deletion.

#### `lboxdlib.actions.set_following`

```python
set_following(session, target, following, *, retry_attempts=3, retry_backoff_seconds=2.0, timeout=None)
```

Request a follow state and return Letterboxd's response as a FollowResult.

``desired_state`` says whether the response indicates the requested state
was achieved or was already in place. ``following`` is the requested
state; it is not a separate check of the current state.

#### `lboxdlib.actions.set_review_like_state`

```python
set_review_like_state(session, target, liked, *, referer='https://letterboxd.com/activity/')
```

Set the like state for a Letterboxd review/diary viewing.

This is a desired-state setter, not a blind toggle.

**Examples:**

set_review_like_state(session, 1358506798, True)
set_review_like_state(session, "viewing:1358506798", False)
set_review_like_state(session, review_url, True)
set_review_like_state(session, diary_entry_result, False)

<details class="proven-route" open markdown="1">
<summary>Proven route</summary>

POST /s/viewing:{viewing_id}/like/

</details>

<details class="proven-payload" open markdown="1">
<summary>Proven payload</summary>

liked=true&__csrf={csrf}
liked=false&__csrf={csrf}

</details>

#### `lboxdlib.actions.set_watched`

```python
set_watched(session, film_id, watched, slug=None)
```

POST /s/film:{id}/watch/

Uses numeric film_id / uid, not lid.

<details class="form-body" open markdown="1">
<summary>Form body</summary>

watched=true|false
__csrf=<csrf>

</details>

#### `lboxdlib.actions.set_watchlist`

```python
set_watchlist(session, lid, watchlisted, slug=None)
```

Set a film's watchlist state.

#### `lboxdlib.actions.settings`

**Classes:**

- [**ChangePasswordError**](#lboxdlib.actions.settings.ChangePasswordError) – 
- [**ChangePasswordResult**](#lboxdlib.actions.settings.ChangePasswordResult) – 
- [**ExportUserDataResult**](#lboxdlib.actions.settings.ExportUserDataResult) – 
- [**UpdateProfileError**](#lboxdlib.actions.settings.UpdateProfileError) – 
- [**UpdateProfileResult**](#lboxdlib.actions.settings.UpdateProfileResult) – 

**Functions:**

- [**change_password**](#lboxdlib.actions.settings.change_password) – Change the password for the authenticated Letterboxd account.
- [**export_user_data**](#lboxdlib.actions.settings.export_user_data) – Download the authenticated user's Letterboxd data export ZIP.
- [**update_bio**](#lboxdlib.actions.settings.update_bio) – Update the authenticated user's Letterboxd bio.

**Attributes:**

- [**AUTH_SETTINGS_URL**](#lboxdlib.actions.settings.AUTH_SETTINGS_URL) – 
- [**CHANGE_PASSWORD_URL**](#lboxdlib.actions.settings.CHANGE_PASSWORD_URL) – 
- [**EXPORT_DATA_URL**](#lboxdlib.actions.settings.EXPORT_DATA_URL) – 
- [**EXPORT_SETTINGS_URL**](#lboxdlib.actions.settings.EXPORT_SETTINGS_URL) – 
- [**PROFILE_SETTINGS_URL**](#lboxdlib.actions.settings.PROFILE_SETTINGS_URL) – 
- [**UPDATE_USER_URL**](#lboxdlib.actions.settings.UPDATE_USER_URL) – 

##### `lboxdlib.actions.settings.AUTH_SETTINGS_URL`

```python
AUTH_SETTINGS_URL = f'{BASE_URL}/settings/auth/'
```

##### `lboxdlib.actions.settings.CHANGE_PASSWORD_URL`

```python
CHANGE_PASSWORD_URL = f'{BASE_URL}/user/change-password.do'
```

##### `lboxdlib.actions.settings.ChangePasswordError`

```python
ChangePasswordError(result)
```

Bases: <code>[RuntimeError](#RuntimeError)</code>

**Attributes:**

- [**result**](#lboxdlib.actions.settings.ChangePasswordError.result) – 

###### `lboxdlib.actions.settings.ChangePasswordError.result`

```python
result = result
```

##### `lboxdlib.actions.settings.ChangePasswordResult`

```python
ChangePasswordResult(result, csrf, messages, error_codes, error_fields, raw)
```

**Functions:**

- [**from_payload**](#lboxdlib.actions.settings.ChangePasswordResult.from_payload) – 

**Attributes:**

- [**csrf**](#lboxdlib.actions.settings.ChangePasswordResult.csrf) (<code>[str](#str) | None</code>) – 
- [**error_codes**](#lboxdlib.actions.settings.ChangePasswordResult.error_codes) (<code>[tuple](#tuple)[[str](#str), ...]</code>) – 
- [**error_fields**](#lboxdlib.actions.settings.ChangePasswordResult.error_fields) (<code>[tuple](#tuple)[[str](#str), ...]</code>) – 
- [**messages**](#lboxdlib.actions.settings.ChangePasswordResult.messages) (<code>[tuple](#tuple)[[str](#str), ...]</code>) – 
- [**ok**](#lboxdlib.actions.settings.ChangePasswordResult.ok) (<code>[bool](#bool)</code>) – 
- [**raw**](#lboxdlib.actions.settings.ChangePasswordResult.raw) (<code>[dict](#dict)[[str](#str), [Any](#typing.Any)]</code>) – 
- [**result**](#lboxdlib.actions.settings.ChangePasswordResult.result) (<code>[bool](#bool)</code>) – 

###### `lboxdlib.actions.settings.ChangePasswordResult.csrf`

```python
csrf: str | None
```

###### `lboxdlib.actions.settings.ChangePasswordResult.error_codes`

```python
error_codes: tuple[str, ...]
```

###### `lboxdlib.actions.settings.ChangePasswordResult.error_fields`

```python
error_fields: tuple[str, ...]
```

###### `lboxdlib.actions.settings.ChangePasswordResult.from_payload`

```python
from_payload(payload)
```

###### `lboxdlib.actions.settings.ChangePasswordResult.messages`

```python
messages: tuple[str, ...]
```

###### `lboxdlib.actions.settings.ChangePasswordResult.ok`

```python
ok: bool
```

###### `lboxdlib.actions.settings.ChangePasswordResult.raw`

```python
raw: dict[str, Any]
```

###### `lboxdlib.actions.settings.ChangePasswordResult.result`

```python
result: bool
```

##### `lboxdlib.actions.settings.EXPORT_DATA_URL`

```python
EXPORT_DATA_URL = f'{BASE_URL}/data/export/'
```

##### `lboxdlib.actions.settings.EXPORT_SETTINGS_URL`

```python
EXPORT_SETTINGS_URL = f'{BASE_URL}/user/exportdata/'
```

##### `lboxdlib.actions.settings.ExportUserDataResult`

```python
ExportUserDataResult(path, filename, size_bytes, content_type)
```

**Attributes:**

- [**content_type**](#lboxdlib.actions.settings.ExportUserDataResult.content_type) (<code>[str](#str)</code>) – 
- [**filename**](#lboxdlib.actions.settings.ExportUserDataResult.filename) (<code>[str](#str)</code>) – 
- [**path**](#lboxdlib.actions.settings.ExportUserDataResult.path) (<code>[Path](#pathlib.Path)</code>) – 
- [**size_bytes**](#lboxdlib.actions.settings.ExportUserDataResult.size_bytes) (<code>[int](#int)</code>) – 

###### `lboxdlib.actions.settings.ExportUserDataResult.content_type`

```python
content_type: str
```

###### `lboxdlib.actions.settings.ExportUserDataResult.filename`

```python
filename: str
```

###### `lboxdlib.actions.settings.ExportUserDataResult.path`

```python
path: Path
```

###### `lboxdlib.actions.settings.ExportUserDataResult.size_bytes`

```python
size_bytes: int
```

##### `lboxdlib.actions.settings.PROFILE_SETTINGS_URL`

```python
PROFILE_SETTINGS_URL = f'{BASE_URL}/settings/'
```

##### `lboxdlib.actions.settings.UPDATE_USER_URL`

```python
UPDATE_USER_URL = f'{BASE_URL}/user/update.do'
```

##### `lboxdlib.actions.settings.UpdateProfileError`

```python
UpdateProfileError(result)
```

Bases: <code>[RuntimeError](#RuntimeError)</code>

**Attributes:**

- [**result**](#lboxdlib.actions.settings.UpdateProfileError.result) – 

###### `lboxdlib.actions.settings.UpdateProfileError.result`

```python
result = result
```

##### `lboxdlib.actions.settings.UpdateProfileResult`

```python
UpdateProfileResult(result, csrf, messages, error_codes, error_fields, raw, show_adult_content, facebook_page, instagram_page, imdb_page, youtube_page, tiktok_page, bluesky_page, threads_page)
```

**Functions:**

- [**from_payload**](#lboxdlib.actions.settings.UpdateProfileResult.from_payload) – 

**Attributes:**

- [**bluesky_page**](#lboxdlib.actions.settings.UpdateProfileResult.bluesky_page) (<code>[str](#str) | None</code>) – 
- [**csrf**](#lboxdlib.actions.settings.UpdateProfileResult.csrf) (<code>[str](#str) | None</code>) – 
- [**error_codes**](#lboxdlib.actions.settings.UpdateProfileResult.error_codes) (<code>[tuple](#tuple)[[str](#str), ...]</code>) – 
- [**error_fields**](#lboxdlib.actions.settings.UpdateProfileResult.error_fields) (<code>[tuple](#tuple)[[str](#str), ...]</code>) – 
- [**facebook_page**](#lboxdlib.actions.settings.UpdateProfileResult.facebook_page) (<code>[str](#str) | None</code>) – 
- [**imdb_page**](#lboxdlib.actions.settings.UpdateProfileResult.imdb_page) (<code>[str](#str) | None</code>) – 
- [**instagram_page**](#lboxdlib.actions.settings.UpdateProfileResult.instagram_page) (<code>[str](#str) | None</code>) – 
- [**messages**](#lboxdlib.actions.settings.UpdateProfileResult.messages) (<code>[tuple](#tuple)[[str](#str), ...]</code>) – 
- [**ok**](#lboxdlib.actions.settings.UpdateProfileResult.ok) (<code>[bool](#bool)</code>) – 
- [**raw**](#lboxdlib.actions.settings.UpdateProfileResult.raw) (<code>[dict](#dict)[[str](#str), [Any](#typing.Any)]</code>) – 
- [**result**](#lboxdlib.actions.settings.UpdateProfileResult.result) (<code>[bool](#bool)</code>) – 
- [**show_adult_content**](#lboxdlib.actions.settings.UpdateProfileResult.show_adult_content) (<code>[bool](#bool) | None</code>) – 
- [**threads_page**](#lboxdlib.actions.settings.UpdateProfileResult.threads_page) (<code>[str](#str) | None</code>) – 
- [**tiktok_page**](#lboxdlib.actions.settings.UpdateProfileResult.tiktok_page) (<code>[str](#str) | None</code>) – 
- [**youtube_page**](#lboxdlib.actions.settings.UpdateProfileResult.youtube_page) (<code>[str](#str) | None</code>) – 

###### `lboxdlib.actions.settings.UpdateProfileResult.bluesky_page`

```python
bluesky_page: str | None
```

###### `lboxdlib.actions.settings.UpdateProfileResult.csrf`

```python
csrf: str | None
```

###### `lboxdlib.actions.settings.UpdateProfileResult.error_codes`

```python
error_codes: tuple[str, ...]
```

###### `lboxdlib.actions.settings.UpdateProfileResult.error_fields`

```python
error_fields: tuple[str, ...]
```

###### `lboxdlib.actions.settings.UpdateProfileResult.facebook_page`

```python
facebook_page: str | None
```

###### `lboxdlib.actions.settings.UpdateProfileResult.from_payload`

```python
from_payload(payload)
```

###### `lboxdlib.actions.settings.UpdateProfileResult.imdb_page`

```python
imdb_page: str | None
```

###### `lboxdlib.actions.settings.UpdateProfileResult.instagram_page`

```python
instagram_page: str | None
```

###### `lboxdlib.actions.settings.UpdateProfileResult.messages`

```python
messages: tuple[str, ...]
```

###### `lboxdlib.actions.settings.UpdateProfileResult.ok`

```python
ok: bool
```

###### `lboxdlib.actions.settings.UpdateProfileResult.raw`

```python
raw: dict[str, Any]
```

###### `lboxdlib.actions.settings.UpdateProfileResult.result`

```python
result: bool
```

###### `lboxdlib.actions.settings.UpdateProfileResult.show_adult_content`

```python
show_adult_content: bool | None
```

###### `lboxdlib.actions.settings.UpdateProfileResult.threads_page`

```python
threads_page: str | None
```

###### `lboxdlib.actions.settings.UpdateProfileResult.tiktok_page`

```python
tiktok_page: str | None
```

###### `lboxdlib.actions.settings.UpdateProfileResult.youtube_page`

```python
youtube_page: str | None
```

##### `lboxdlib.actions.settings.change_password`

```python
change_password(session, current_password, new_password, *, confirm_password=None, save=True, validate=True, raise_on_error=True)
```

Change the password for the authenticated Letterboxd account.

**Parameters:**

- **session** (<code>[LBoxdSession](#lboxdlib.auth.LBoxdSession)</code>) – 
Authenticated LBoxdSession.
- **current_password** (<code>[str](#str)</code>) – 
Current Letterboxd password.
- **new_password** (<code>[str](#str)</code>) – 
Desired new password.
- **confirm_password** (<code>[str](#str) | None</code>) – 
Confirmation value sent to Letterboxd. Defaults to new_password.
Exposed mainly for tests or for deliberately surfacing mismatch errors.
- **save** (<code>[bool](#bool)</code>) – 
If True, persist updated cookies to session.json_path after success.
- **validate** (<code>[bool](#bool)</code>) – 
If True, perform a protected GET after success to ensure the updated
cookie jar still represents a signed-in session.
- **raise_on_error** (<code>[bool](#bool)</code>) – 
If True, raise ChangePasswordError when Letterboxd returns result=false.

**Returns:**

- <code>[ChangePasswordResult](#lboxdlib.actions.settings.ChangePasswordResult)</code> – ChangePasswordResult containing Letterboxd's messages/error codes.

##### `lboxdlib.actions.settings.export_user_data`

```python
export_user_data(session, destination='.', *, overwrite=False)
```

Download the authenticated user's Letterboxd data export ZIP.

**Parameters:**

- **session** (<code>[LBoxdSession](#lboxdlib.auth.LBoxdSession)</code>) – 
Authenticated LBoxdSession.
- **destination** (<code>[str](#str) | [Path](#pathlib.Path)</code>) – 
Directory in which to save the server-provided filename, or an
explicit .zip path.
- **overwrite** (<code>[bool](#bool)</code>) – 
Whether an existing destination file may be replaced.

**Returns:**

- <code>[ExportUserDataResult](#lboxdlib.actions.settings.ExportUserDataResult)</code> – Information about the downloaded export.

##### `lboxdlib.actions.settings.update_bio`

```python
update_bio(session, bio, *, save=True, raise_on_error=True)
```

Update the authenticated user's Letterboxd bio.

This fetches the current profile settings form, changes only the bio field,
and submits the full form back to /user/update.do.

#### `lboxdlib.actions.summarize_choices`

```python
summarize_choices(choices)
```

Display-independent summary for logging/testing.

#### `lboxdlib.actions.toggle_watched`

```python
toggle_watched(session, *, film_id, slug=None)
```

Toggle watched state by first reading current metadata.

#### `lboxdlib.actions.toggle_watchlist`

```python
toggle_watchlist(session, *, film_id, lid, slug=None)
```

Toggle watchlist state by first reading current metadata.

film_id is required to read current state.
lid is required to mutate watchlist state.

#### `lboxdlib.actions.unfollow_user`

```python
unfollow_user(session, target, **kwargs)
```

Unfollow one member.

#### `lboxdlib.actions.unfollow_users`

```python
unfollow_users(session, users, *, stop_after=-1, retry_attempts=3, retry_backoff_seconds=2.0, timeout=None)
```

Unfollow an explicit list of members.

#### `lboxdlib.actions.unlike_review`

```python
unlike_review(session, target, *, referer='https://letterboxd.com/activity/')
```

Unlike a Letterboxd review/diary viewing.

#### `lboxdlib.actions.update_bio`

```python
update_bio(session, bio, *, save=True, raise_on_error=True)
```

Update the authenticated user's Letterboxd bio.

This fetches the current profile settings form, changes only the bio field,
and submits the full form back to /user/update.do.

#### `lboxdlib.actions.update_diary_entry`

```python
update_diary_entry(session, entry, *, base_payload=None, rating=UNSET, review_text=UNSET, tags=UNSET, viewing_date=UNSET, rewatch=UNSET, like=UNSET, contains_spoilers=UNSET, privacy_policy=UNSET, referer='https://letterboxd.com/films/')
```

Update an existing Letterboxd diary entry.

<details class="preferred" open markdown="1">
<summary>Preferred</summary>

updated = update_diary_entry(
    session,
    created,
    review_text="Updated review.",
    like=True,
)

</details>

<details class="raw-entry-id-path" open markdown="1">
<summary>Raw entry-id path</summary>

updated = update_diary_entry(
    session,
    "ePmttr",
    base_payload=created.payload,
    like=True,
)

</details>

<details class="important" open markdown="1">
<summary>Important</summary>

entry_id is the API log-entry id, not the numeric viewing id.

</details>

#### `lboxdlib.actions.watch`

**Functions:**

- [**add_to_watchlist**](#lboxdlib.actions.watch.add_to_watchlist) – Add a film to the user's watchlist.
- [**get_metadata**](#lboxdlib.actions.watch.get_metadata) – Batch fetch watched + watchlisted state.
- [**get_watched_status**](#lboxdlib.actions.watch.get_watched_status) – Batch watched-only convenience wrapper.
- [**get_watchlist_status**](#lboxdlib.actions.watch.get_watchlist_status) – Batch watchlist-only convenience wrapper.
- [**remove_from_watchlist**](#lboxdlib.actions.watch.remove_from_watchlist) – Remove a film from the user's watchlist.
- [**set_watched**](#lboxdlib.actions.watch.set_watched) – POST /s/film:{id}/watch/
- [**set_watchlist**](#lboxdlib.actions.watch.set_watchlist) – Set a film's watchlist state.
- [**toggle_watched**](#lboxdlib.actions.watch.toggle_watched) – Toggle watched state by first reading current metadata.
- [**toggle_watchlist**](#lboxdlib.actions.watch.toggle_watchlist) – Toggle watchlist state by first reading current metadata.

**Attributes:**

- [**BASE_URL**](#lboxdlib.actions.watch.BASE_URL) – 

##### `lboxdlib.actions.watch.BASE_URL`

```python
BASE_URL = 'https://letterboxd.com'
```

##### `lboxdlib.actions.watch.add_to_watchlist`

```python
add_to_watchlist(session, lid, slug=None)
```

Add a film to the user's watchlist.

lid  = Letterboxd short code, e.g. "Tywk"
slug = film slug, used only for Referer when available

##### `lboxdlib.actions.watch.get_metadata`

```python
get_metadata(session, film_ids)
```

Batch fetch watched + watchlisted state.

**Returns:**

- <code>[Dict](#typing.Dict)[[int](#int), [Dict](#typing.Dict)[[str](#str), [bool](#bool)]]</code> – {
1324074: {
    "watched": True,
    "watchlisted": False,
}
- <code>[Dict](#typing.Dict)[[int](#int), [Dict](#typing.Dict)[[str](#str), [bool](#bool)]]</code> – }

##### `lboxdlib.actions.watch.get_watched_status`

```python
get_watched_status(session, film_ids)
```

Batch watched-only convenience wrapper.

##### `lboxdlib.actions.watch.get_watchlist_status`

```python
get_watchlist_status(session, film_ids)
```

Batch watchlist-only convenience wrapper.

##### `lboxdlib.actions.watch.remove_from_watchlist`

```python
remove_from_watchlist(session, lid, slug=None)
```

Remove a film from the user's watchlist.

##### `lboxdlib.actions.watch.set_watched`

```python
set_watched(session, film_id, watched, slug=None)
```

POST /s/film:{id}/watch/

Uses numeric film_id / uid, not lid.

<details class="form-body" open markdown="1">
<summary>Form body</summary>

watched=true|false
__csrf=<csrf>

</details>

##### `lboxdlib.actions.watch.set_watchlist`

```python
set_watchlist(session, lid, watchlisted, slug=None)
```

Set a film's watchlist state.

##### `lboxdlib.actions.watch.toggle_watched`

```python
toggle_watched(session, *, film_id, slug=None)
```

Toggle watched state by first reading current metadata.

##### `lboxdlib.actions.watch.toggle_watchlist`

```python
toggle_watchlist(session, *, film_id, lid, slug=None)
```

Toggle watchlist state by first reading current metadata.

film_id is required to read current state.
lid is required to mutate watchlist state.

### `lboxdlib.auth`

Core Letterboxd session management using curl_cffi.

This module intentionally preserves the working surface of the original
lb_session.py while adding server-safe cookie helpers and a public LBoxdSession
wrapper object.

Responsibilities:
- create curl_cffi sessions with the selected browser impersonation
- perform Letterboxd login
- serialize/deserialize Letterboxd cookies
- load/save cookie JSON for CLI use
- extract signed-in username and CSRF token
- expose LBoxdSession as a drop-in session-like object with convenience
  properties for signed-in user and CSRF
- keep get_signed_in_user()/get_csrf() safe for both raw curl sessions and
  LBoxdSession wrappers

It does not know about FastAPI, local server users, encrypted storage, or any
higher-level Letterboxd feature modules.

NOTE: Let curl-cffi set browser-like headers. Attempting to override too much
header state is very likely to make Letterboxd/Cloudflare requests fail.

**Classes:**

- [**LBoxdSession**](#lboxdlib.auth.LBoxdSession) – Session-like Letterboxd client backed by curl_cffi.requests.Session.

**Functions:**

- [**ensure_session**](#lboxdlib.auth.ensure_session) – Return an authenticated or permanently anonymous LBoxdSession.
- [**get_csrf**](#lboxdlib.auth.get_csrf) – Return the Letterboxd CSRF token.
- [**get_signed_in_user**](#lboxdlib.auth.get_signed_in_user) – Return the logged-in Letterboxd username.

**Attributes:**

- [**ANONYMOUS_PRIME_URL**](#lboxdlib.auth.ANONYMOUS_PRIME_URL) – 
- [**BASE_URL**](#lboxdlib.auth.BASE_URL) – 
- [**COOKIE_PATH**](#lboxdlib.auth.COOKIE_PATH) – 
- [**CookieInput**](#lboxdlib.auth.CookieInput) – 
- [**CookieRecord**](#lboxdlib.auth.CookieRecord) – 
- [**DEFAULT_COOKIE_DOMAIN**](#lboxdlib.auth.DEFAULT_COOKIE_DOMAIN) – 
- [**DEFAULT_COOKIE_PATH**](#lboxdlib.auth.DEFAULT_COOKIE_PATH) – 
- [**IMPERSONATE**](#lboxdlib.auth.IMPERSONATE) – 
- [**LOGIN_POST_URL**](#lboxdlib.auth.LOGIN_POST_URL) – 
- [**LboxdSession**](#lboxdlib.auth.LboxdSession) – 
- [**SIGNIN_URL**](#lboxdlib.auth.SIGNIN_URL) – 

#### `lboxdlib.auth.ANONYMOUS_PRIME_URL`

```python
ANONYMOUS_PRIME_URL = SIGNIN_URL
```

#### `lboxdlib.auth.BASE_URL`

```python
BASE_URL = 'https://letterboxd.com'
```

#### `lboxdlib.auth.COOKIE_PATH`

```python
COOKIE_PATH = Path('~/.lb_session.json').expanduser()
```

#### `lboxdlib.auth.CookieInput`

```python
CookieInput = Iterable[CookieRecord] | Mapping[str, str]
```

#### `lboxdlib.auth.CookieRecord`

```python
CookieRecord = dict[str, Any]
```

#### `lboxdlib.auth.DEFAULT_COOKIE_DOMAIN`

```python
DEFAULT_COOKIE_DOMAIN = '.letterboxd.com'
```

#### `lboxdlib.auth.DEFAULT_COOKIE_PATH`

```python
DEFAULT_COOKIE_PATH = '/'
```

#### `lboxdlib.auth.IMPERSONATE`

```python
IMPERSONATE = 'chrome'
```

#### `lboxdlib.auth.LBoxdSession`

```python
LBoxdSession(json_path=COOKIE_PATH, cookies=None, *, auto=True, username=None, password=None, anonymous=False)
```

Session-like Letterboxd client backed by curl_cffi.requests.Session.

LBoxdSession is a thin wrapper/proxy. Existing library code can continue to
call session.get(...), session.post(...), session.patch(...), session.cookies,
etc. Unknown attributes are delegated to the wrapped curl_cffi Session.

An authenticated LBoxdSession is only valid if it has both:
- a signed-in Letterboxd username cookie
- a CSRF cookie

Pass anonymous=True to create a permanently unauthenticated client. This
skips cookie-file lookup and credential prompting entirely.

Call set_anonymous() on an authenticated instance to temporarily route
requests through a separate anonymous curl_cffi Session. That isolated
session may retain anonymous Letterboxd/Cloudflare cookies acquired while
priming, but it never inherits the authenticated session's cookies, default
headers, or HTTP authentication. The authenticated session remains intact
and can be restored with set_anonymous(False).

**Parameters:**

- **json_path** (<code>[Path](#pathlib.Path) | [str](#str)</code>) – 
Plaintext cookie JSON path for local CLI/REPL use.
- **cookies** (<code>[CookieInput](#lboxdlib.auth.CookieInput) | None</code>) – 
Optional cookies used to construct the session immediately. This may
be either the JSON-safe list produced by session_to_cookie_list() or
a simple name/value mapping such as session.cookies.get_dict(). If
supplied, the cookies are written to json_path after validation.
- **auto** (<code>[bool](#bool)</code>) – 
If True and json_path does not contain a valid session, prompt for
username/password and perform login. If False, raise instead.
- **username** (<code>[str](#str) | None</code>) – 
Optional Letterboxd username. If supplied with password and no valid
local cookie session is available, login via lb_login() instead of
prompting.
- **password** (<code>[str](#str) | None</code>) – 
Optional Letterboxd password. Must be supplied together with username.
- **anonymous** (<code>[bool](#bool)</code>) – 
If True, construct a permanently unauthenticated client without
reading json_path or prompting for credentials. cookies, username,
and password cannot be supplied in this mode. The anonymous HTTP
session is primed lazily before its first request.

**Functions:**

- [**close**](#lboxdlib.auth.LBoxdSession.close) – Close both authenticated and isolated anonymous sessions.
- [**delete**](#lboxdlib.auth.LBoxdSession.delete) – 
- [**from_raw_session**](#lboxdlib.auth.LBoxdSession.from_raw_session) – Backwards-compatible alias for from_session().
- [**from_session**](#lboxdlib.auth.LBoxdSession.from_session) – Wrap an existing curl_cffi.requests.Session.
- [**get**](#lboxdlib.auth.LBoxdSession.get) – 
- [**head**](#lboxdlib.auth.LBoxdSession.head) – 
- [**options**](#lboxdlib.auth.LBoxdSession.options) – 
- [**patch**](#lboxdlib.auth.LBoxdSession.patch) – 
- [**post**](#lboxdlib.auth.LBoxdSession.post) – 
- [**prime_anonymous**](#lboxdlib.auth.LBoxdSession.prime_anonymous) – Prime the isolated anonymous session with Letterboxd.
- [**put**](#lboxdlib.auth.LBoxdSession.put) – 
- [**refresh**](#lboxdlib.auth.LBoxdSession.refresh) – Refresh username/csrf convenience properties from current cookies.
- [**request**](#lboxdlib.auth.LBoxdSession.request) – Send a request through either anonymous or authenticated routing.
- [**save**](#lboxdlib.auth.LBoxdSession.save) – Serialize and save this session's cookies.
- [**set_anonymous**](#lboxdlib.auth.LBoxdSession.set_anonymous) – Enable or disable anonymous request routing.
- [**to_cookie_list**](#lboxdlib.auth.LBoxdSession.to_cookie_list) – Return JSON-safe cookie records for this session.

**Attributes:**

- [**anonymous**](#lboxdlib.auth.LBoxdSession.anonymous) (<code>[bool](#bool)</code>) – Return True when requests are being sent without session identity.
- [**authenticated**](#lboxdlib.auth.LBoxdSession.authenticated) (<code>[bool](#bool)</code>) – Return True when authenticated routing is currently active.
- [**csrf**](#lboxdlib.auth.LBoxdSession.csrf) (<code>[str](#str) | None</code>) – Return the CSRF token belonging to the currently active session.
- [**has_authenticated_session**](#lboxdlib.auth.LBoxdSession.has_authenticated_session) (<code>[bool](#bool)</code>) – Return True if an authenticated session is available to restore.
- [**is_anonymous**](#lboxdlib.auth.LBoxdSession.is_anonymous) (<code>[bool](#bool)</code>) – Convenience alias for anonymous.
- [**json_path**](#lboxdlib.auth.LBoxdSession.json_path) – 
- [**raw**](#lboxdlib.auth.LBoxdSession.raw) (<code>[Session](#curl_cffi.requests.Session)</code>) – Return the currently active underlying curl_cffi Session.
- [**signed_in_user**](#lboxdlib.auth.LBoxdSession.signed_in_user) (<code>[str](#str) | None</code>) – Return the active username, or None while routing anonymously.
- [**username**](#lboxdlib.auth.LBoxdSession.username) (<code>[str](#str) | None</code>) – Alias for signed_in_user.

##### `lboxdlib.auth.LBoxdSession.anonymous`

```python
anonymous: bool
```

Return True when requests are being sent without session identity.

##### `lboxdlib.auth.LBoxdSession.authenticated`

```python
authenticated: bool
```

Return True when authenticated routing is currently active.

##### `lboxdlib.auth.LBoxdSession.close`

```python
close()
```

Close both authenticated and isolated anonymous sessions.

##### `lboxdlib.auth.LBoxdSession.csrf`

```python
csrf: str | None
```

Return the CSRF token belonging to the currently active session.

##### `lboxdlib.auth.LBoxdSession.delete`

```python
delete(url, **kwargs)
```

##### `lboxdlib.auth.LBoxdSession.from_raw_session`

```python
from_raw_session(session, json_path=COOKIE_PATH, *, save=False)
```

Backwards-compatible alias for from_session().

##### `lboxdlib.auth.LBoxdSession.from_session`

```python
from_session(session, json_path=COOKIE_PATH, *, save=False)
```

Wrap an existing curl_cffi.requests.Session.

The supplied session must already be authenticated. Construction raises
RuntimeError if the session does not contain the signed-in username cookie
and CSRF cookie required by LBoxdSession.

**Parameters:**

- **session** (<code>[Session](#curl_cffi.requests.Session)</code>) – 
Existing authenticated curl_cffi.requests.Session.
- **json_path** (<code>[Path](#pathlib.Path) | [str](#str)</code>) – 
Cookie JSON path associated with this wrapper.
- **save** (<code>[bool](#bool)</code>) – 
If True, serialize the supplied session's cookies to json_path.

##### `lboxdlib.auth.LBoxdSession.get`

```python
get(url, **kwargs)
```

##### `lboxdlib.auth.LBoxdSession.has_authenticated_session`

```python
has_authenticated_session: bool
```

Return True if an authenticated session is available to restore.

##### `lboxdlib.auth.LBoxdSession.head`

```python
head(url, **kwargs)
```

##### `lboxdlib.auth.LBoxdSession.is_anonymous`

```python
is_anonymous: bool
```

Convenience alias for anonymous.

##### `lboxdlib.auth.LBoxdSession.json_path`

```python
json_path = Path(json_path).expanduser()
```

##### `lboxdlib.auth.LBoxdSession.options`

```python
options(url, **kwargs)
```

##### `lboxdlib.auth.LBoxdSession.patch`

```python
patch(url, **kwargs)
```

##### `lboxdlib.auth.LBoxdSession.post`

```python
post(url, **kwargs)
```

##### `lboxdlib.auth.LBoxdSession.prime_anonymous`

```python
prime_anonymous(*, force=False)
```

Prime the isolated anonymous session with Letterboxd.

Priming visits the sign-in page without account cookies. This allows
Letterboxd/Cloudflare to establish any anonymous cookies required by
later public requests. It happens automatically before the first
anonymous request; callers may use force=True to refresh the anonymous
cookie jar after a later 403 response.

##### `lboxdlib.auth.LBoxdSession.put`

```python
put(url, **kwargs)
```

##### `lboxdlib.auth.LBoxdSession.raw`

```python
raw: requests.Session
```

Return the currently active underlying curl_cffi Session.

##### `lboxdlib.auth.LBoxdSession.refresh`

```python
refresh()
```

Refresh username/csrf convenience properties from current cookies.

##### `lboxdlib.auth.LBoxdSession.request`

```python
request(method, url, **kwargs)
```

Send a request through either anonymous or authenticated routing.

##### `lboxdlib.auth.LBoxdSession.save`

```python
save(path=None)
```

Serialize and save this session's cookies.

##### `lboxdlib.auth.LBoxdSession.set_anonymous`

```python
set_anonymous(enabled=True)
```

Enable or disable anonymous request routing.

While enabled, request(), get(), post(), head(), and the other standard
HTTP verb helpers use an isolated anonymous curl_cffi Session. It may
keep cookies acquired anonymously during priming, but it never receives
cookies, default headers, or HTTP auth from the authenticated session.
Cookie and Authorization values supplied directly to a call are also
removed so anonymous mode fails closed.

The wrapped authenticated session is not altered. Call
set_anonymous(False) to resume authenticated requests.

##### `lboxdlib.auth.LBoxdSession.signed_in_user`

```python
signed_in_user: str | None
```

Return the active username, or None while routing anonymously.

##### `lboxdlib.auth.LBoxdSession.to_cookie_list`

```python
to_cookie_list()
```

Return JSON-safe cookie records for this session.

##### `lboxdlib.auth.LBoxdSession.username`

```python
username: str | None
```

Alias for signed_in_user.

#### `lboxdlib.auth.LOGIN_POST_URL`

```python
LOGIN_POST_URL = f'{BASE_URL}/user/login.do'
```

#### `lboxdlib.auth.LboxdSession`

```python
LboxdSession = LBoxdSession
```

#### `lboxdlib.auth.SIGNIN_URL`

```python
SIGNIN_URL = f'{BASE_URL}/sign-in/'
```

#### `lboxdlib.auth.ensure_session`

```python
ensure_session(cookie_path=COOKIE_PATH, auto=True, *, username=None, password=None, anonymous=False)
```

Return an authenticated or permanently anonymous LBoxdSession.

Behavior:
- If anonymous=True, do not inspect cookie_path or prompt for credentials.
- If a valid cookie file exists, load it.
- Otherwise, if username and password are supplied, login via lb_login().
- Otherwise, when auto=True, prompt for username/password.
- Otherwise, raise.

This preserves the CLI/REPL convenience path while allowing non-interactive
callers to pass credentials directly.

#### `lboxdlib.auth.get_csrf`

```python
get_csrf(session)
```

Return the Letterboxd CSRF token.

For LBoxdSession, prefer the validated/cached convenience property. For raw
curl_cffi sessions, read the cookie directly. This avoids duplicating wrapper
state while preserving compatibility with raw-session internals.

#### `lboxdlib.auth.get_signed_in_user`

```python
get_signed_in_user(session)
```

Return the logged-in Letterboxd username.

For LBoxdSession, prefer the validated/cached convenience property. For raw
curl_cffi sessions, read the cookie directly. This keeps the helper safe for
both public wrapper usage and lower-level login/bootstrap code.


### `lboxdlib.fetchers`

Network fetch helpers grouped by Letterboxd resource type.

**Modules:**

- [**activity**](#lboxdlib.fetchers.activity) – Activity feed fetcher for Letterboxd activity pages and AJAX fragments.
- [**comments**](#lboxdlib.fetchers.comments) – Letterboxd review-comment fetch helpers.
- [**diary**](#lboxdlib.fetchers.diary) – Read-only fetching of numbered Letterboxd diary pages.
- [**films**](#lboxdlib.fetchers.films) – Film-page fetch helpers.
- [**pages**](#lboxdlib.fetchers.pages) – 
- [**reviews**](#lboxdlib.fetchers.reviews) – Letterboxd review fetch helpers.
- [**tags**](#lboxdlib.fetchers.tags) – Fetch tags from a review or a Letterboxd search.
- [**users**](#lboxdlib.fetchers.users) – Letterboxd user/member fetch helpers.

**Classes:**

- [**ReviewLiker**](#lboxdlib.fetchers.ReviewLiker) – One member who liked at least one matching review activity row.

**Functions:**

- [**determine_pronouns_for_users**](#lboxdlib.fetchers.determine_pronouns_for_users) – Fetch users and establish their pronouns from their own activity feeds.
- [**diff_members**](#lboxdlib.fetchers.diff_members) – Return member slugs unique to each of two member collections.
- [**fetch_activities**](#lboxdlib.fetchers.fetch_activities) – Fetch, parse, and optionally hydrate Letterboxd activity rows.
- [**fetch_activity**](#lboxdlib.fetchers.fetch_activity) – Singular-name alias for :func:`fetch_activities`.
- [**fetch_activity_html_pages**](#lboxdlib.fetchers.fetch_activity_html_pages) – Fetch Letterboxd activity pages/fragments with activity-aware pagination.
- [**fetch_comment_updates**](#lboxdlib.fetchers.fetch_comment_updates) – Fetch comment-state changes after a known Letterboxd timestamp.
- [**fetch_comments_section**](#lboxdlib.fetchers.fetch_comments_section) – Fetch and parse the full comments-section snapshot for a viewing.
- [**fetch_diary**](#lboxdlib.fetchers.fetch_diary) – Fetch diary pages with the supplied session and return DiaryEntry records.
- [**fetch_films**](#lboxdlib.fetchers.fetch_films) – Fetch paginated Letterboxd film pages and return parsed films.
- [**fetch_follower_users**](#lboxdlib.fetchers.fetch_follower_users) – Fetch followers of ``username`` or of the signed-in user.
- [**fetch_following_users**](#lboxdlib.fetchers.fetch_following_users) – Fetch users followed by ``username`` or by the signed-in user.
- [**fetch_lids**](#lboxdlib.fetchers.fetch_lids) – Fetch paginated Letterboxd film pages and return film lids.
- [**fetch_members**](#lboxdlib.fetchers.fetch_members) – Member-vocabulary alias for :func:`fetch_users`.
- [**fetch_review_and_diary_activity**](#lboxdlib.fetchers.fetch_review_and_diary_activity) – Fetch and parse diary-entry and review activity rows.
- [**fetch_review_and_diary_activity_html_pages**](#lboxdlib.fetchers.fetch_review_and_diary_activity_html_pages) – Fetch diary-entry and review activity for the signed-in /activity/ stream.
- [**fetch_review_like_events**](#lboxdlib.fetchers.fetch_review_like_events) – Fetch review-like events from an activity stream.
- [**fetch_review_liker_names**](#lboxdlib.fetchers.fetch_review_liker_names) – Return unique review-liker display names in newest-first feed order.
- [**fetch_review_likers**](#lboxdlib.fetchers.fetch_review_likers) – Return unique members who liked matching reviews over ``pages`` pages.
- [**fetch_reviews**](#lboxdlib.fetchers.fetch_reviews) – Fetch reviews from a detail page or a paginated listing.
- [**fetch_tags**](#lboxdlib.fetchers.fetch_tags) – Fetch tags from a full review URL or a mixed or tag-only search URL.
- [**fetch_users**](#lboxdlib.fetchers.fetch_users) – Fetch paginated Letterboxd member pages and return UserSummary objects.
- [**members_from_review**](#lboxdlib.fetchers.members_from_review) – Collect members who liked the supplied reviews.

#### `lboxdlib.fetchers.ReviewLiker`

```python
ReviewLiker(slug, displayName, url=None, likeCount=0, activityIds=list(), reviewUrls=list(), filmNames=list(), filmSlugs=list(), newestDatetime=None, oldestDatetime=None)
```

One member who liked at least one matching review activity row.

``likeCount`` counts matching incoming activity occurrences, not the
member's lifetime likes. Lists preserve newest-first activity order and
omit duplicate values.

**Attributes:**

- [**activityIds**](#lboxdlib.fetchers.ReviewLiker.activityIds) (<code>[list](#list)[[str](#str)]</code>) – 
- [**displayName**](#lboxdlib.fetchers.ReviewLiker.displayName) (<code>[str](#str) | None</code>) – 
- [**filmNames**](#lboxdlib.fetchers.ReviewLiker.filmNames) (<code>[list](#list)[[str](#str)]</code>) – 
- [**filmSlugs**](#lboxdlib.fetchers.ReviewLiker.filmSlugs) (<code>[list](#list)[[str](#str)]</code>) – 
- [**likeCount**](#lboxdlib.fetchers.ReviewLiker.likeCount) (<code>[int](#int)</code>) – 
- [**newestDatetime**](#lboxdlib.fetchers.ReviewLiker.newestDatetime) (<code>[str](#str) | None</code>) – 
- [**oldestDatetime**](#lboxdlib.fetchers.ReviewLiker.oldestDatetime) (<code>[str](#str) | None</code>) – 
- [**reviewUrls**](#lboxdlib.fetchers.ReviewLiker.reviewUrls) (<code>[list](#list)[[str](#str)]</code>) – 
- [**slug**](#lboxdlib.fetchers.ReviewLiker.slug) (<code>[str](#str) | None</code>) – 
- [**url**](#lboxdlib.fetchers.ReviewLiker.url) (<code>[str](#str) | None</code>) – 

##### `lboxdlib.fetchers.ReviewLiker.activityIds`

```python
activityIds: list[str] = field(default_factory=list)
```

##### `lboxdlib.fetchers.ReviewLiker.displayName`

```python
displayName: str | None
```

##### `lboxdlib.fetchers.ReviewLiker.filmNames`

```python
filmNames: list[str] = field(default_factory=list)
```

##### `lboxdlib.fetchers.ReviewLiker.filmSlugs`

```python
filmSlugs: list[str] = field(default_factory=list)
```

##### `lboxdlib.fetchers.ReviewLiker.likeCount`

```python
likeCount: int = 0
```

##### `lboxdlib.fetchers.ReviewLiker.newestDatetime`

```python
newestDatetime: str | None = None
```

##### `lboxdlib.fetchers.ReviewLiker.oldestDatetime`

```python
oldestDatetime: str | None = None
```

##### `lboxdlib.fetchers.ReviewLiker.reviewUrls`

```python
reviewUrls: list[str] = field(default_factory=list)
```

##### `lboxdlib.fetchers.ReviewLiker.slug`

```python
slug: str | None
```

##### `lboxdlib.fetchers.ReviewLiker.url`

```python
url: str | None = None
```

#### `lboxdlib.fetchers.activity`

Activity feed fetcher for Letterboxd activity pages and AJAX fragments.

<details class="important-boundary" open markdown="1">
<summary>Important boundary</summary>

Server-side activity filters are only valid for the signed-in Friends
activity stream at:

    https://letterboxd.com/activity/

Member activity pages such as:

    https://letterboxd.com/{member}/activity/

should be fetched without activity filter params. Those pages can contain
mixed row families: reviews, diary/rating rows, review references, follows,
list activity, watchlist activity, and other activity rows that the parser
should preserve as typed items or BasicActivity.

</details>

<details class="common-use" open markdown="1">
<summary>Common use</summary>

fetch_activities(session, "https://letterboxd.com/activity/")
fetch_activities(session, "https://letterboxd.com/abandonchimp/activity/")

</details>

<details class="filtered-signed-in-stream-examples" open markdown="1">
<summary>Filtered signed-in stream examples</summary>

fetch_activities(
    session,
    "https://letterboxd.com/activity/",
    activity_filter_preset="reviews",
)

fetch_review_and_diary_activity(session, "https://letterboxd.com/activity/")

</details>

**Classes:**

- [**ActivityAjaxSpec**](#lboxdlib.fetchers.activity.ActivityAjaxSpec) – 
- [**ReviewLiker**](#lboxdlib.fetchers.activity.ReviewLiker) – One member who liked at least one matching review activity row.

**Functions:**

- [**activity_ajax_spec**](#lboxdlib.fetchers.activity.activity_ajax_spec) – Return the AJAX request contract for a Letterboxd activity URL.
- [**activity_filter_params**](#lboxdlib.fetchers.activity.activity_filter_params) – Normalize activity filters into Letterboxd query params.
- [**fetch_activities**](#lboxdlib.fetchers.activity.fetch_activities) – Fetch, parse, and optionally hydrate Letterboxd activity rows.
- [**fetch_activity**](#lboxdlib.fetchers.activity.fetch_activity) – Singular-name alias for :func:`fetch_activities`.
- [**fetch_activity_html_pages**](#lboxdlib.fetchers.activity.fetch_activity_html_pages) – Fetch Letterboxd activity pages/fragments with activity-aware pagination.
- [**fetch_review_activity**](#lboxdlib.fetchers.activity.fetch_review_activity) – Fetch and parse review-only activity for the signed-in /activity/ stream.
- [**fetch_review_activity_html_pages**](#lboxdlib.fetchers.activity.fetch_review_activity_html_pages) – Fetch review-only activity fragments for the signed-in /activity/ stream.
- [**fetch_review_and_diary_activity**](#lboxdlib.fetchers.activity.fetch_review_and_diary_activity) – Fetch and parse diary-entry and review activity rows.
- [**fetch_review_and_diary_activity_html_pages**](#lboxdlib.fetchers.activity.fetch_review_and_diary_activity_html_pages) – Fetch diary-entry and review activity for the signed-in /activity/ stream.
- [**fetch_review_like_events**](#lboxdlib.fetchers.activity.fetch_review_like_events) – Fetch review-like events from an activity stream.
- [**fetch_review_liker_names**](#lboxdlib.fetchers.activity.fetch_review_liker_names) – Return unique review-liker display names in newest-first feed order.
- [**fetch_review_likers**](#lboxdlib.fetchers.activity.fetch_review_likers) – Return unique members who liked matching reviews over ``pages`` pages.
- [**review_like_events**](#lboxdlib.fetchers.activity.review_like_events) – Return compact activity rows representing likes of reviews.
- [**summarize_review_likers**](#lboxdlib.fetchers.activity.summarize_review_likers) – Aggregate review-like activity into one newest-first row per actor.

**Attributes:**

- [**ACTIVITY_FILTER_PRESETS**](#lboxdlib.fetchers.activity.ACTIVITY_FILTER_PRESETS) (<code>[dict](#dict)[[str](#str), [tuple](#tuple)[[tuple](#tuple)[[str](#str), [str](#str)], ...]]</code>) – 
- [**ActivityFilters**](#lboxdlib.fetchers.activity.ActivityFilters) – 
- [**BROWSER_REVIEWISH_ACTIVITY_FILTERS**](#lboxdlib.fetchers.activity.BROWSER_REVIEWISH_ACTIVITY_FILTERS) (<code>[tuple](#tuple)[[tuple](#tuple)[[str](#str), [str](#str)], ...]</code>) – 
- [**DEFAULT_FRIENDS_ACTIVITY_FILTERS**](#lboxdlib.fetchers.activity.DEFAULT_FRIENDS_ACTIVITY_FILTERS) (<code>[tuple](#tuple)[[tuple](#tuple)[[str](#str), [str](#str)], ...]</code>) – 
- [**DIARY_AND_REVIEW_ACTIVITY_FILTERS**](#lboxdlib.fetchers.activity.DIARY_AND_REVIEW_ACTIVITY_FILTERS) (<code>[tuple](#tuple)[[tuple](#tuple)[[str](#str), [str](#str)], ...]</code>) – 
- [**DIARY_ONLY_ACTIVITY_FILTERS**](#lboxdlib.fetchers.activity.DIARY_ONLY_ACTIVITY_FILTERS) (<code>[tuple](#tuple)[[tuple](#tuple)[[str](#str), [str](#str)], ...]</code>) – 
- [**FRIENDS_ONLY_ACTIVITY_FILTERS**](#lboxdlib.fetchers.activity.FRIENDS_ONLY_ACTIVITY_FILTERS) (<code>[tuple](#tuple)[[tuple](#tuple)[[str](#str), [str](#str)], ...]</code>) – 
- [**REVIEW_ONLY_ACTIVITY_FILTERS**](#lboxdlib.fetchers.activity.REVIEW_ONLY_ACTIVITY_FILTERS) (<code>[tuple](#tuple)[[tuple](#tuple)[[str](#str), [str](#str)], ...]</code>) – 

##### `lboxdlib.fetchers.activity.ACTIVITY_FILTER_PRESETS`

```python
ACTIVITY_FILTER_PRESETS: dict[str, tuple[tuple[str, str], ...]] = {'all': DEFAULT_FRIENDS_ACTIVITY_FILTERS, 'friends_only': FRIENDS_ONLY_ACTIVITY_FILTERS, 'following_only': FRIENDS_ONLY_ACTIVITY_FILTERS, 'browser_reviewish': BROWSER_REVIEWISH_ACTIVITY_FILTERS, 'diary_reviews': DIARY_AND_REVIEW_ACTIVITY_FILTERS, 'reviews_diary': DIARY_AND_REVIEW_ACTIVITY_FILTERS, 'review_diary': DIARY_AND_REVIEW_ACTIVITY_FILTERS, 'reviews': REVIEW_ONLY_ACTIVITY_FILTERS, 'review': REVIEW_ONLY_ACTIVITY_FILTERS, 'review_only': REVIEW_ONLY_ACTIVITY_FILTERS, 'diary': DIARY_ONLY_ACTIVITY_FILTERS, 'diary_entries': DIARY_ONLY_ACTIVITY_FILTERS, 'diary_only': DIARY_ONLY_ACTIVITY_FILTERS, 'none': ()}
```

##### `lboxdlib.fetchers.activity.ActivityAjaxSpec`

```python
ActivityAjaxSpec(ajax_url, referer, base_params, mode, initial_after=None, prefer_ajax_first_page=False)
```

**Attributes:**

- [**ajax_url**](#lboxdlib.fetchers.activity.ActivityAjaxSpec.ajax_url) (<code>[str](#str)</code>) – 
- [**base_params**](#lboxdlib.fetchers.activity.ActivityAjaxSpec.base_params) (<code>[tuple](#tuple)[[tuple](#tuple)[[str](#str), [str](#str)], ...]</code>) – 
- [**initial_after**](#lboxdlib.fetchers.activity.ActivityAjaxSpec.initial_after) (<code>[str](#str) | None</code>) – 
- [**mode**](#lboxdlib.fetchers.activity.ActivityAjaxSpec.mode) (<code>[str](#str)</code>) – 
- [**prefer_ajax_first_page**](#lboxdlib.fetchers.activity.ActivityAjaxSpec.prefer_ajax_first_page) (<code>[bool](#bool)</code>) – 
- [**referer**](#lboxdlib.fetchers.activity.ActivityAjaxSpec.referer) (<code>[str](#str)</code>) – 

###### `lboxdlib.fetchers.activity.ActivityAjaxSpec.ajax_url`

```python
ajax_url: str
```

###### `lboxdlib.fetchers.activity.ActivityAjaxSpec.base_params`

```python
base_params: tuple[tuple[str, str], ...]
```

###### `lboxdlib.fetchers.activity.ActivityAjaxSpec.initial_after`

```python
initial_after: str | None = None
```

###### `lboxdlib.fetchers.activity.ActivityAjaxSpec.mode`

```python
mode: str
```

###### `lboxdlib.fetchers.activity.ActivityAjaxSpec.prefer_ajax_first_page`

```python
prefer_ajax_first_page: bool = False
```

###### `lboxdlib.fetchers.activity.ActivityAjaxSpec.referer`

```python
referer: str
```

##### `lboxdlib.fetchers.activity.ActivityFilters`

```python
ActivityFilters = str | Mapping[str, bool | str | int] | Sequence[str] | Sequence[tuple[str, bool | str | int]] | None
```

##### `lboxdlib.fetchers.activity.BROWSER_REVIEWISH_ACTIVITY_FILTERS`

```python
BROWSER_REVIEWISH_ACTIVITY_FILTERS: tuple[tuple[str, str], ...] = (('listComments', 'true'), ('lists', 'true'), ('reviewComments', 'true'), ('reviews', 'true'), ('storyComments', 'true'), ('storyLikes', 'true'))
```

##### `lboxdlib.fetchers.activity.DEFAULT_FRIENDS_ACTIVITY_FILTERS`

```python
DEFAULT_FRIENDS_ACTIVITY_FILTERS: tuple[tuple[str, str], ...] = (('diaryEntries', 'true'), ('follows', 'true'), ('incomingActivity', 'true'), ('listComments', 'true'), ('listLikes', 'true'), ('lists', 'true'), ('reviewComments', 'true'), ('reviewLikes', 'true'), ('reviews', 'true'), ('stories', 'true'), ('storyComments', 'true'), ('storyLikes', 'true'), ('watchlistAdditions', 'true'), ('yourActivity', 'true'))
```

##### `lboxdlib.fetchers.activity.DIARY_AND_REVIEW_ACTIVITY_FILTERS`

```python
DIARY_AND_REVIEW_ACTIVITY_FILTERS: tuple[tuple[str, str], ...] = (('diaryEntries', 'true'), ('reviews', 'true'))
```

##### `lboxdlib.fetchers.activity.DIARY_ONLY_ACTIVITY_FILTERS`

```python
DIARY_ONLY_ACTIVITY_FILTERS: tuple[tuple[str, str], ...] = (('diaryEntries', 'true'),)
```

##### `lboxdlib.fetchers.activity.FRIENDS_ONLY_ACTIVITY_FILTERS`

```python
FRIENDS_ONLY_ACTIVITY_FILTERS: tuple[tuple[str, str], ...] = tuple(pair for pair in DEFAULT_FRIENDS_ACTIVITY_FILTERS if pair[0] not in {'incomingActivity', 'yourActivity'})
```

##### `lboxdlib.fetchers.activity.REVIEW_ONLY_ACTIVITY_FILTERS`

```python
REVIEW_ONLY_ACTIVITY_FILTERS: tuple[tuple[str, str], ...] = (('reviews', 'true'),)
```

##### `lboxdlib.fetchers.activity.ReviewLiker`

```python
ReviewLiker(slug, displayName, url=None, likeCount=0, activityIds=list(), reviewUrls=list(), filmNames=list(), filmSlugs=list(), newestDatetime=None, oldestDatetime=None)
```

One member who liked at least one matching review activity row.

``likeCount`` counts matching incoming activity occurrences, not the
member's lifetime likes. Lists preserve newest-first activity order and
omit duplicate values.

**Attributes:**

- [**activityIds**](#lboxdlib.fetchers.activity.ReviewLiker.activityIds) (<code>[list](#list)[[str](#str)]</code>) – 
- [**displayName**](#lboxdlib.fetchers.activity.ReviewLiker.displayName) (<code>[str](#str) | None</code>) – 
- [**filmNames**](#lboxdlib.fetchers.activity.ReviewLiker.filmNames) (<code>[list](#list)[[str](#str)]</code>) – 
- [**filmSlugs**](#lboxdlib.fetchers.activity.ReviewLiker.filmSlugs) (<code>[list](#list)[[str](#str)]</code>) – 
- [**likeCount**](#lboxdlib.fetchers.activity.ReviewLiker.likeCount) (<code>[int](#int)</code>) – 
- [**newestDatetime**](#lboxdlib.fetchers.activity.ReviewLiker.newestDatetime) (<code>[str](#str) | None</code>) – 
- [**oldestDatetime**](#lboxdlib.fetchers.activity.ReviewLiker.oldestDatetime) (<code>[str](#str) | None</code>) – 
- [**reviewUrls**](#lboxdlib.fetchers.activity.ReviewLiker.reviewUrls) (<code>[list](#list)[[str](#str)]</code>) – 
- [**slug**](#lboxdlib.fetchers.activity.ReviewLiker.slug) (<code>[str](#str) | None</code>) – 
- [**url**](#lboxdlib.fetchers.activity.ReviewLiker.url) (<code>[str](#str) | None</code>) – 

###### `lboxdlib.fetchers.activity.ReviewLiker.activityIds`

```python
activityIds: list[str] = field(default_factory=list)
```

###### `lboxdlib.fetchers.activity.ReviewLiker.displayName`

```python
displayName: str | None
```

###### `lboxdlib.fetchers.activity.ReviewLiker.filmNames`

```python
filmNames: list[str] = field(default_factory=list)
```

###### `lboxdlib.fetchers.activity.ReviewLiker.filmSlugs`

```python
filmSlugs: list[str] = field(default_factory=list)
```

###### `lboxdlib.fetchers.activity.ReviewLiker.likeCount`

```python
likeCount: int = 0
```

###### `lboxdlib.fetchers.activity.ReviewLiker.newestDatetime`

```python
newestDatetime: str | None = None
```

###### `lboxdlib.fetchers.activity.ReviewLiker.oldestDatetime`

```python
oldestDatetime: str | None = None
```

###### `lboxdlib.fetchers.activity.ReviewLiker.reviewUrls`

```python
reviewUrls: list[str] = field(default_factory=list)
```

###### `lboxdlib.fetchers.activity.ReviewLiker.slug`

```python
slug: str | None
```

###### `lboxdlib.fetchers.activity.ReviewLiker.url`

```python
url: str | None = None
```

##### `lboxdlib.fetchers.activity.activity_ajax_spec`

```python
activity_ajax_spec(session, url, *, activity_filters=None, activity_filter_preset='all', include_all_friends_filters=None)
```

Return the AJAX request contract for a Letterboxd activity URL.

<details class="supported-visible-routes" open markdown="1">
<summary>Supported visible routes</summary>

/activity/
    Signed-in Friends stream. Uses ``/{viewer}/following/`` and is the
    only route on which activity filter query parameters are valid.

/activity/incoming/
    Signed-in incoming stream. Uses ``/{viewer}/incoming/`` without
    Friends activity-filter query parameters.

/activity/you/
    Signed-in personal stream. Uses the member-style ``/{viewer}/``
    AJAX endpoint without Friends activity-filter query parameters.

/{member}/activity/
    Public/member activity page. Uses ``/{member}/`` without filters.

/ajax/activity-pagination/{...}/
    Explicit AJAX route. Existing non-filter parameters are preserved
    and ``after`` is separated as the initial cursor. Browser-observed
    activity GETs do not require a ``__csrf`` query parameter.

</details>

##### `lboxdlib.fetchers.activity.activity_filter_params`

```python
activity_filter_params(activity_filters=None, *, preset='all')
```

Normalize activity filters into Letterboxd query params.

**Parameters:**

- **activity_filters** (<code>[ActivityFilters](#lboxdlib.fetchers.activity.ActivityFilters)</code>) – 
- None: use ``preset``.
- str: treated as a preset name.
- mapping: {"reviews": True, "reviewLikes": False}; truthy values
  become ``name=true`` and falsey values are omitted.
- sequence[str]: each string becomes ``name=true``.
- sequence[tuple[str, value]]: truthy values are emitted.
- **preset** (<code>[str](#str)</code>) – 
One of ``all``, ``diary_reviews``, ``reviews``, ``diary``,
``browser_reviewish``, or ``none``.

##### `lboxdlib.fetchers.activity.fetch_activities`

```python
fetch_activities(session, url, *, start=1, pages=20, verbose=False, include_raw_html=False, hydrate_likes=True, strict_hydration=True, metadata_batch_size=100, activity_filters=None, activity_filter_preset='all', include_all_friends_filters=None, request_timeout=30.0)
```

Fetch, parse, and optionally hydrate Letterboxd activity rows.

##### `lboxdlib.fetchers.activity.fetch_activity`

```python
fetch_activity(session, url, *, start=1, pages=20, verbose=False, include_raw_html=False, hydrate_likes=True, strict_hydration=True, metadata_batch_size=100, activity_filters=None, activity_filter_preset='all', include_all_friends_filters=None, request_timeout=30.0)
```

Singular-name alias for :func:`fetch_activities`.

New code should use ``fetch_activities`` because the function returns a
collection and follows the naming convention used by ``fetch_films``,
``fetch_reviews``, and ``fetch_users``.

##### `lboxdlib.fetchers.activity.fetch_activity_html_pages`

```python
fetch_activity_html_pages(session, url, *, start=1, pages=20, verbose=False, activity_filters=None, activity_filter_preset='all', include_all_friends_filters=None, request_timeout=30.0)
```

Fetch Letterboxd activity pages/fragments with activity-aware pagination.

``pages`` is the number of returned pages beginning at ``start``. Earlier
pages are still fetched when necessary to obtain the ``after`` cursor.

Signed-in Friends, incoming, and personal streams use their browser-
observed AJAX-first contracts. Personal activity uses the member-style
``/{viewer}/`` endpoint; incoming uses ``/{viewer}/incoming/``. Only the
Friends stream accepts activity-filter query parameters.

``request_timeout`` is passed to each HTTP GET. Use ``None`` to retain the
session implementation's unlimited/default timeout behavior.

##### `lboxdlib.fetchers.activity.fetch_review_activity`

```python
fetch_review_activity(session, url='https://letterboxd.com/activity/', *, start=1, pages=20, verbose=False, include_raw_html=False, hydrate_likes=False, strict_hydration=False, metadata_batch_size=100)
```

Fetch and parse review-only activity for the signed-in /activity/ stream.

##### `lboxdlib.fetchers.activity.fetch_review_activity_html_pages`

```python
fetch_review_activity_html_pages(session, url='https://letterboxd.com/activity/', *, start=1, pages=20, verbose=False)
```

Fetch review-only activity fragments for the signed-in /activity/ stream.

For member activity URLs, server-side filters are not applied; use
``fetch_activities`` and filter parsed ReviewActivity items client-side if
needed.

##### `lboxdlib.fetchers.activity.fetch_review_and_diary_activity`

```python
fetch_review_and_diary_activity(session, url='https://letterboxd.com/activity/', *, start=1, pages=20, verbose=False, include_raw_html=False, hydrate_likes=False, strict_hydration=False, metadata_batch_size=100)
```

Fetch and parse diary-entry and review activity rows.

On the signed-in /activity/ stream this uses the ``diary_reviews`` server
filter. On member activity pages, server-side filters are not applied and
mixed row types are expected.

##### `lboxdlib.fetchers.activity.fetch_review_and_diary_activity_html_pages`

```python
fetch_review_and_diary_activity_html_pages(session, url='https://letterboxd.com/activity/', *, start=1, pages=20, verbose=False)
```

Fetch diary-entry and review activity for the signed-in /activity/ stream.

For member activity URLs, server-side filters are not applied.

##### `lboxdlib.fetchers.activity.fetch_review_like_events`

```python
fetch_review_like_events(session, url='https://letterboxd.com/activity/incoming/', *, start=1, pages=20, verbose=False, only_own_reviews=True, include_raw_html=False)
```

Fetch review-like events from an activity stream.

The default scans the signed-in incoming stream. With
``only_own_reviews=True`` (the default), compact likes are retained only
when the review URL identifies the signed-in member as its owner.

##### `lboxdlib.fetchers.activity.fetch_review_liker_names`

```python
fetch_review_liker_names(session, url='https://letterboxd.com/activity/incoming/', *, start=1, pages=20, verbose=False, only_own_reviews=True)
```

Return unique review-liker display names in newest-first feed order.

##### `lboxdlib.fetchers.activity.fetch_review_likers`

```python
fetch_review_likers(session, url='https://letterboxd.com/activity/incoming/', *, start=1, pages=20, verbose=False, only_own_reviews=True)
```

Return unique members who liked matching reviews over ``pages`` pages.

##### `lboxdlib.fetchers.activity.review_like_events`

```python
review_like_events(items, *, review_owner_slug=None)
```

Return compact activity rows representing likes of reviews.

``review_owner_slug`` can restrict results to reviews owned by one member.
Matching is case-insensitive. The returned rows remain in feed order.

##### `lboxdlib.fetchers.activity.summarize_review_likers`

```python
summarize_review_likers(items, *, review_owner_slug=None)
```

Aggregate review-like activity into one newest-first row per actor.

#### `lboxdlib.fetchers.comments`

Letterboxd review-comment fetch helpers.

**Functions:**

- [**fetch_comment_updates**](#lboxdlib.fetchers.comments.fetch_comment_updates) – Fetch comment-state changes after a known Letterboxd timestamp.
- [**fetch_comments_section**](#lboxdlib.fetchers.comments.fetch_comments_section) – Fetch and parse the full comments-section snapshot for a viewing.

##### `lboxdlib.fetchers.comments.fetch_comment_updates`

```python
fetch_comment_updates(session, viewing_id, since)
```

Fetch comment-state changes after a known Letterboxd timestamp.

Letterboxd's observed delta endpoint returns an empty ``comment-list`` when
there are no changes and returns changed/new/deleted comment records when
state has advanced. Cursor advancement policy is intentionally left to the
caller.

##### `lboxdlib.fetchers.comments.fetch_comments_section`

```python
fetch_comments_section(session, viewing_id)
```

Fetch and parse the full comments-section snapshot for a viewing.

Uses the CSI endpoint observed on full review-page loads. The caller's
supplied session is used unchanged; this function does not create a session
or supply browser headers.

#### `lboxdlib.fetchers.determine_pronouns_for_users`

```python
determine_pronouns_for_users(session, user_list_url, *, user_start=1, user_pages=None, activity_pages=20, verbose=False)
```

Fetch users and establish their pronouns from their own activity feeds.

Only conservative Letterboxd activity templates tied to the actor are used.
Review/comment prose does not count as evidence. Existing pronouns on a
``UserSummary`` are preserved and combined with activity evidence.

Review-like hydration is disabled because it is unrelated to pronoun
detection and would add unnecessary metadata requests.

#### `lboxdlib.fetchers.diary`

Read-only fetching of numbered Letterboxd diary pages.

**Functions:**

- [**fetch_diary**](#lboxdlib.fetchers.diary.fetch_diary) – Fetch diary pages with the supplied session and return DiaryEntry records.

##### `lboxdlib.fetchers.diary.fetch_diary`

```python
fetch_diary(session, url, *, start=1, pages=None, verbose=False)
```

Fetch diary pages with the supplied session and return DiaryEntry records.

``url`` is a diary URL/path, including any sort/filter segments and query.
``start`` is the first numbered page; ``pages=None`` reads to the end and
``pages=0`` makes no requests. Review pages are not fetched: their links
are retained in ``review_url`` and review text remains unknown.

#### `lboxdlib.fetchers.diff_members`

```python
diff_members(ls1, ls2, group=None, session=None)
```

Return member slugs unique to each of two member collections.

#### `lboxdlib.fetchers.fetch_activities`

```python
fetch_activities(session, url, *, start=1, pages=20, verbose=False, include_raw_html=False, hydrate_likes=True, strict_hydration=True, metadata_batch_size=100, activity_filters=None, activity_filter_preset='all', include_all_friends_filters=None, request_timeout=30.0)
```

Fetch, parse, and optionally hydrate Letterboxd activity rows.

#### `lboxdlib.fetchers.fetch_activity`

```python
fetch_activity(session, url, *, start=1, pages=20, verbose=False, include_raw_html=False, hydrate_likes=True, strict_hydration=True, metadata_batch_size=100, activity_filters=None, activity_filter_preset='all', include_all_friends_filters=None, request_timeout=30.0)
```

Singular-name alias for :func:`fetch_activities`.

New code should use ``fetch_activities`` because the function returns a
collection and follows the naming convention used by ``fetch_films``,
``fetch_reviews``, and ``fetch_users``.

#### `lboxdlib.fetchers.fetch_activity_html_pages`

```python
fetch_activity_html_pages(session, url, *, start=1, pages=20, verbose=False, activity_filters=None, activity_filter_preset='all', include_all_friends_filters=None, request_timeout=30.0)
```

Fetch Letterboxd activity pages/fragments with activity-aware pagination.

``pages`` is the number of returned pages beginning at ``start``. Earlier
pages are still fetched when necessary to obtain the ``after`` cursor.

Signed-in Friends, incoming, and personal streams use their browser-
observed AJAX-first contracts. Personal activity uses the member-style
``/{viewer}/`` endpoint; incoming uses ``/{viewer}/incoming/``. Only the
Friends stream accepts activity-filter query parameters.

``request_timeout`` is passed to each HTTP GET. Use ``None`` to retain the
session implementation's unlimited/default timeout behavior.

#### `lboxdlib.fetchers.fetch_comment_updates`

```python
fetch_comment_updates(session, viewing_id, since)
```

Fetch comment-state changes after a known Letterboxd timestamp.

Letterboxd's observed delta endpoint returns an empty ``comment-list`` when
there are no changes and returns changed/new/deleted comment records when
state has advanced. Cursor advancement policy is intentionally left to the
caller.

#### `lboxdlib.fetchers.fetch_comments_section`

```python
fetch_comments_section(session, viewing_id)
```

Fetch and parse the full comments-section snapshot for a viewing.

Uses the CSI endpoint observed on full review-page loads. The caller's
supplied session is used unchanged; this function does not create a session
or supply browser headers.

#### `lboxdlib.fetchers.fetch_diary`

```python
fetch_diary(session, url, *, start=1, pages=None, verbose=False)
```

Fetch diary pages with the supplied session and return DiaryEntry records.

``url`` is a diary URL/path, including any sort/filter segments and query.
``start`` is the first numbered page; ``pages=None`` reads to the end and
``pages=0`` makes no requests. Review pages are not fetched: their links
are retained in ``review_url`` and review text remains unknown.

#### `lboxdlib.fetchers.fetch_films`

```python
fetch_films(session, url, *, start=1, pages=None, verbose=False)
```

Fetch paginated Letterboxd film pages and return parsed films.

#### `lboxdlib.fetchers.fetch_follower_users`

```python
fetch_follower_users(session, *, username=None, start=1, pages=None, verbose=False)
```

Fetch followers of ``username`` or of the signed-in user.

#### `lboxdlib.fetchers.fetch_following_users`

```python
fetch_following_users(session, *, username=None, start=1, pages=None, verbose=False)
```

Fetch users followed by ``username`` or by the signed-in user.

#### `lboxdlib.fetchers.fetch_lids`

```python
fetch_lids(session, url, *, start=1, pages=None, verbose=False)
```

Fetch paginated Letterboxd film pages and return film lids.

#### `lboxdlib.fetchers.fetch_members`

```python
fetch_members(session, url, *, start=1, pages=None, verbose=False)
```

Member-vocabulary alias for :func:`fetch_users`.

#### `lboxdlib.fetchers.fetch_review_and_diary_activity`

```python
fetch_review_and_diary_activity(session, url='https://letterboxd.com/activity/', *, start=1, pages=20, verbose=False, include_raw_html=False, hydrate_likes=False, strict_hydration=False, metadata_batch_size=100)
```

Fetch and parse diary-entry and review activity rows.

On the signed-in /activity/ stream this uses the ``diary_reviews`` server
filter. On member activity pages, server-side filters are not applied and
mixed row types are expected.

#### `lboxdlib.fetchers.fetch_review_and_diary_activity_html_pages`

```python
fetch_review_and_diary_activity_html_pages(session, url='https://letterboxd.com/activity/', *, start=1, pages=20, verbose=False)
```

Fetch diary-entry and review activity for the signed-in /activity/ stream.

For member activity URLs, server-side filters are not applied.

#### `lboxdlib.fetchers.fetch_review_like_events`

```python
fetch_review_like_events(session, url='https://letterboxd.com/activity/incoming/', *, start=1, pages=20, verbose=False, only_own_reviews=True, include_raw_html=False)
```

Fetch review-like events from an activity stream.

The default scans the signed-in incoming stream. With
``only_own_reviews=True`` (the default), compact likes are retained only
when the review URL identifies the signed-in member as its owner.

#### `lboxdlib.fetchers.fetch_review_liker_names`

```python
fetch_review_liker_names(session, url='https://letterboxd.com/activity/incoming/', *, start=1, pages=20, verbose=False, only_own_reviews=True)
```

Return unique review-liker display names in newest-first feed order.

#### `lboxdlib.fetchers.fetch_review_likers`

```python
fetch_review_likers(session, url='https://letterboxd.com/activity/incoming/', *, start=1, pages=20, verbose=False, only_own_reviews=True)
```

Return unique members who liked matching reviews over ``pages`` pages.

#### `lboxdlib.fetchers.fetch_reviews`

```python
fetch_reviews(session, url, *, start=1, pages=None, verbose=False, want_likers=False, full_reviews=False)
```

Fetch reviews from a detail page or a paginated listing.

With full_reviews=True, fetch the detail pages for listing cards. A card
whose detail is unavailable retains its listing data and isFullReview=False.

#### `lboxdlib.fetchers.fetch_tags`

```python
fetch_tags(session, url, *, pages=None, verbose=False)
```

Fetch tags from a full review URL or a mixed or tag-only search URL.

#### `lboxdlib.fetchers.fetch_users`

```python
fetch_users(session, url, *, start=1, pages=None, verbose=False)
```

Fetch paginated Letterboxd member pages and return UserSummary objects.

#### `lboxdlib.fetchers.films`

Film-page fetch helpers.

**Functions:**

- [**fetch_films**](#lboxdlib.fetchers.films.fetch_films) – Fetch paginated Letterboxd film pages and return parsed films.
- [**fetch_lids**](#lboxdlib.fetchers.films.fetch_lids) – Fetch paginated Letterboxd film pages and return film lids.

##### `lboxdlib.fetchers.films.fetch_films`

```python
fetch_films(session, url, *, start=1, pages=None, verbose=False)
```

Fetch paginated Letterboxd film pages and return parsed films.

##### `lboxdlib.fetchers.films.fetch_lids`

```python
fetch_lids(session, url, *, start=1, pages=None, verbose=False)
```

Fetch paginated Letterboxd film pages and return film lids.

#### `lboxdlib.fetchers.members_from_review`

```python
members_from_review(session, reviews)
```

Collect members who liked the supplied reviews.

#### `lboxdlib.fetchers.pages`

**Classes:**

- [**PaginationInfo**](#lboxdlib.fetchers.pages.PaginationInfo) – Parsed info from Letterboxd's standard numbered pagination.

**Functions:**

- [**apply_browse_transform**](#lboxdlib.fetchers.pages.apply_browse_transform) – Apply filter_sort.BrowseTransform to a URL when requested.
- [**csi_url_for_page**](#lboxdlib.fetchers.pages.csi_url_for_page) – Return a paged CSI URL with /page/{n}/ applied before the query.
- [**detect_pagination_type**](#lboxdlib.fetchers.pages.detect_pagination_type) – Fetch the first visible page and decide how it should be handled.
- [**ensure_page**](#lboxdlib.fetchers.pages.ensure_page) – Return a Letterboxd standard pagination URL with /page/{page}/ applied.
- [**extract_films_browser_csi_src**](#lboxdlib.fetchers.pages.extract_films_browser_csi_src) – Return the films-browser CSI source only when the initial raw HTML is a shell.
- [**fetch_cursored_pages**](#lboxdlib.fetchers.pages.fetch_cursored_pages) – 
- [**fetch_films_browser_csi_pages**](#lboxdlib.fetchers.pages.fetch_films_browser_csi_pages) – Fetch CSI pages for true films-browser shell pages.
- [**fetch_from_pages**](#lboxdlib.fetchers.pages.fetch_from_pages) – Fetch all relevant pages/fragments for a URL.
- [**fetch_next_cursored_page**](#lboxdlib.fetchers.pages.fetch_next_cursored_page) – Fetch one cursor/AJAX page.
- [**fetch_standard_pages**](#lboxdlib.fetchers.pages.fetch_standard_pages) – 
- [**fetch_standard_probe_has_films**](#lboxdlib.fetchers.pages.fetch_standard_probe_has_films) – Probe the explicit /page/1/ URL before accepting CSI.
- [**films_browser_csi_src_from_url**](#lboxdlib.fetchers.pages.films_browser_csi_src_from_url) – Best-effort CSI endpoint synthesis for Letterboxd films-browser URLs.
- [**has_lazy_posters**](#lboxdlib.fetchers.pages.has_lazy_posters) – 
- [**parse_pagination**](#lboxdlib.fetchers.pages.parse_pagination) – 
- [**raise_for_status_with_preview**](#lboxdlib.fetchers.pages.raise_for_status_with_preview) – Raise for HTTP errors, but print a useful preview for 403/429/503 first.
- [**unify_cursored_results**](#lboxdlib.fetchers.pages.unify_cursored_results) – Flatten cursor/AJAX result fragments into a single list of top-level <li> tags.

**Attributes:**

- [**BASE_URL**](#lboxdlib.fetchers.pages.BASE_URL) – 
- [**T**](#lboxdlib.fetchers.pages.T) – 

##### `lboxdlib.fetchers.pages.BASE_URL`

```python
BASE_URL = 'https://letterboxd.com'
```

##### `lboxdlib.fetchers.pages.PaginationInfo`

```python
PaginationInfo(has_pagination, is_first_page, is_last_page, current_page, prev_href, next_href)
```

Parsed info from Letterboxd's standard numbered pagination.

Presence of an enabled <a class="next" href="..."> means there is
another page. Absence means the current page is the last page, or
no standard pagination exists.

**Attributes:**

- [**current_page**](#lboxdlib.fetchers.pages.PaginationInfo.current_page) (<code>[Optional](#typing.Optional)[[int](#int)]</code>) – 
- [**has_pagination**](#lboxdlib.fetchers.pages.PaginationInfo.has_pagination) (<code>[bool](#bool)</code>) – 
- [**is_first_page**](#lboxdlib.fetchers.pages.PaginationInfo.is_first_page) (<code>[bool](#bool)</code>) – 
- [**is_last_page**](#lboxdlib.fetchers.pages.PaginationInfo.is_last_page) (<code>[bool](#bool)</code>) – 
- [**next_href**](#lboxdlib.fetchers.pages.PaginationInfo.next_href) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**prev_href**](#lboxdlib.fetchers.pages.PaginationInfo.prev_href) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 

###### `lboxdlib.fetchers.pages.PaginationInfo.current_page`

```python
current_page: Optional[int]
```

###### `lboxdlib.fetchers.pages.PaginationInfo.has_pagination`

```python
has_pagination: bool
```

###### `lboxdlib.fetchers.pages.PaginationInfo.is_first_page`

```python
is_first_page: bool
```

###### `lboxdlib.fetchers.pages.PaginationInfo.is_last_page`

```python
is_last_page: bool
```

###### `lboxdlib.fetchers.pages.PaginationInfo.next_href`

```python
next_href: Optional[str]
```

###### `lboxdlib.fetchers.pages.PaginationInfo.prev_href`

```python
prev_href: Optional[str]
```

##### `lboxdlib.fetchers.pages.T`

```python
T = TypeVar('T')
```

##### `lboxdlib.fetchers.pages.apply_browse_transform`

```python
apply_browse_transform(url, browse_transform=None)
```

Apply filter_sort.BrowseTransform to a URL when requested.

The import is intentionally lazy so page_handling can still be used in
contexts where filter_sort is not available, unless a transform is passed.

##### `lboxdlib.fetchers.pages.csi_url_for_page`

```python
csi_url_for_page(csi_url, page)
```

Return a paged CSI URL with /page/{n}/ applied before the query.

Page 1 is explicit. This matches the observed Letterboxd films-browser
behavior where the bare CSI endpoint may not return the same parseable
listing fragment as /page/1/.

##### `lboxdlib.fetchers.pages.detect_pagination_type`

```python
detect_pagination_type(session, url, *, verbose=False, browse_transform=None)
```

Fetch the first visible page and decide how it should be handled.

**Returns:**

- <code>[str](#str)</code> – ("standard", html)
- <code>[str](#str)</code> – ("cursor", html)
- <code>[Tuple](#typing.Tuple)[[str](#str), [str](#str)]</code> – ("csi", html)
- <code>[Tuple](#typing.Tuple)[[str](#str), [str](#str)]</code> – ("single", html)

Search pages are treated as cursor pages because their useful result DOM may
live behind /s/search/... rather than in the initially fetched document.

##### `lboxdlib.fetchers.pages.ensure_page`

```python
ensure_page(url, *, page=1)
```

Return a Letterboxd standard pagination URL with /page/{page}/ applied.

Query strings and fragments are preserved, so filtered URLs paginate as:

  /films/by/rating/?filters=show-shorts+hide-watched
  -> /films/by/rating/page/1/?filters=show-shorts+hide-watched

**Examples:**

/foo/bar/                 -> /foo/bar/page/1/
/foo/bar/page/3/          -> /foo/bar/page/1/
/foo/bar/?filters=a+b     -> /foo/bar/page/1/?filters=a+b
https://.../foo/?filters=a+b -> https://.../foo/page/1/?filters=a+b

##### `lboxdlib.fetchers.pages.extract_films_browser_csi_src`

```python
extract_films_browser_csi_src(html, base_url)
```

Return the films-browser CSI source only when the initial raw HTML is a shell.

This intentionally ignores generic CSI blocks, such as list comments.

It also refuses CSI when the HTML already contains LazyPoster DOM, because
that page can be handled by normal extraction / standard pagination.

##### `lboxdlib.fetchers.pages.fetch_cursored_pages`

```python
fetch_cursored_pages(session, url_or_path, *, pages=None, verbose=False)
```

##### `lboxdlib.fetchers.pages.fetch_films_browser_csi_pages`

```python
fetch_films_browser_csi_pages(session, url, first_html, *, start_page=1, pages=None, verbose=False, max_csi_pages=25, csi_max_retries=2, csi_retry_delay_seconds=1.25)
```

Fetch CSI pages for true films-browser shell pages.

CSI has no reliable next-page marker, so this always uses a safety cap.
The cap is a count of CSI pages fetched from start_page, not an absolute
Letterboxd page number. This matters when resuming from a deep page such as
start_page=24.

A page-specific visible URL is used as Referer for each CSI request because
deep CSI pagination is more likely to 403 when every XHR claims to come
from the route root.

##### `lboxdlib.fetchers.pages.fetch_from_pages`

```python
fetch_from_pages(session, url, extract_fn=None, *, start_page=1, pages=None, verbose=False, extract_fn_args=None, browse_transform=None)
```

Fetch all relevant pages/fragments for a URL.

<details class="if-extract_fn-is-none" open markdown="1">
<summary>If extract_fn is None</summary>

returns List[str] of HTML documents/fragments.

</details>

<details class="if-extract_fn-is-provided" open markdown="1">
<summary>If extract_fn is provided</summary>

applies extract_fn(html) to each page and returns a flattened list.

</details>

<details class="if-browse_transform-is-provided" open markdown="1">
<summary>If browse_transform is provided</summary>

first applies filter_sort.transform_letterboxd_url(url, browse_transform),
then paginates the transformed URL.

</details>

##### `lboxdlib.fetchers.pages.fetch_next_cursored_page`

```python
fetch_next_cursored_page(session, url_or_path, *, cursor=None, verbose=False)
```

Fetch one cursor/AJAX page.

For search URLs, this mirrors the browser request shape:

  visible:
    https://letterboxd.com/search/films/test/?adult

  AJAX:
    https://letterboxd.com/s/search/films/test/?adult&__csrf=...

  next page:
    https://letterboxd.com/s/search/films/test/?adult&cursor=...&__csrf=...

##### `lboxdlib.fetchers.pages.fetch_standard_pages`

```python
fetch_standard_pages(session, url, *, start_page=1, pages=None, verbose=False, browse_transform=None)
```

##### `lboxdlib.fetchers.pages.fetch_standard_probe_has_films`

```python
fetch_standard_probe_has_films(session, url, *, verbose=False)
```

Probe the explicit /page/1/ URL before accepting CSI.

This probe is deliberately non-fatal. Letterboxd/Cloudflare may block
the visible /page/1/ document even when the films-browser CSI endpoint
works. A 403/429/503 here only means "do not use standard pagination";
it must not abort collection.

##### `lboxdlib.fetchers.pages.films_browser_csi_src_from_url`

```python
films_browser_csi_src_from_url(url)
```

Best-effort CSI endpoint synthesis for Letterboxd films-browser URLs.

This fallback is used when Cloudflare blocks the visible /films/... page
before we can read the page shell and extract the .csi[data-src] value.

**Examples:**

/films/genre/horror/
  -> /csi/films/films-browser-list/genre/horror/?esiAllowFilters=true

/films/genre/thriller+-horror/?filters=hide-shorts+hide-documentaries
  -> /csi/films/films-browser-list/genre/thriller+-horror/
     ?esiAllowFilters=true&filters=hide-shorts+hide-documentaries

Returns None for non-film-browser routes.

##### `lboxdlib.fetchers.pages.has_lazy_posters`

```python
has_lazy_posters(html)
```

##### `lboxdlib.fetchers.pages.parse_pagination`

```python
parse_pagination(html)
```

##### `lboxdlib.fetchers.pages.raise_for_status_with_preview`

```python
raise_for_status_with_preview(response, *, context='HTTP request', verbose=False)
```

Raise for HTTP errors, but print a useful preview for 403/429/503 first.

This is for diagnosing whether failures are Letterboxd application errors,
Cloudflare/challenge pages, stale clearance cookies, or malformed requests.
It intentionally does not retry or change request behavior.

##### `lboxdlib.fetchers.pages.unify_cursored_results`

```python
unify_cursored_results(pages)
```

Flatten cursor/AJAX result fragments into a single list of top-level <li> tags.

Each page is expected to have one result <ul> with data-cursor.

#### `lboxdlib.fetchers.reviews`

Letterboxd review fetch helpers.

**Functions:**

- [**fetch_reviews**](#lboxdlib.fetchers.reviews.fetch_reviews) – Fetch reviews from a detail page or a paginated listing.

##### `lboxdlib.fetchers.reviews.fetch_reviews`

```python
fetch_reviews(session, url, *, start=1, pages=None, verbose=False, want_likers=False, full_reviews=False)
```

Fetch reviews from a detail page or a paginated listing.

With full_reviews=True, fetch the detail pages for listing cards. A card
whose detail is unavailable retains its listing data and isFullReview=False.

#### `lboxdlib.fetchers.tags`

Fetch tags from a review or a Letterboxd search.

**Functions:**

- [**fetch_tags**](#lboxdlib.fetchers.tags.fetch_tags) – Fetch tags from a full review URL or a mixed or tag-only search URL.

##### `lboxdlib.fetchers.tags.fetch_tags`

```python
fetch_tags(session, url, *, pages=None, verbose=False)
```

Fetch tags from a full review URL or a mixed or tag-only search URL.

#### `lboxdlib.fetchers.users`

Letterboxd user/member fetch helpers.

**Functions:**

- [**determine_pronouns_for_users**](#lboxdlib.fetchers.users.determine_pronouns_for_users) – Fetch users and establish their pronouns from their own activity feeds.
- [**diff_members**](#lboxdlib.fetchers.users.diff_members) – Return member slugs unique to each of two member collections.
- [**fetch_follower_users**](#lboxdlib.fetchers.users.fetch_follower_users) – Fetch followers of ``username`` or of the signed-in user.
- [**fetch_following_users**](#lboxdlib.fetchers.users.fetch_following_users) – Fetch users followed by ``username`` or by the signed-in user.
- [**fetch_members**](#lboxdlib.fetchers.users.fetch_members) – Member-vocabulary alias for :func:`fetch_users`.
- [**fetch_users**](#lboxdlib.fetchers.users.fetch_users) – Fetch paginated Letterboxd member pages and return UserSummary objects.
- [**members_from_review**](#lboxdlib.fetchers.users.members_from_review) – Collect members who liked the supplied reviews.

**Attributes:**

- [**diff_users**](#lboxdlib.fetchers.users.diff_users) – 
- [**fetch_follower_members**](#lboxdlib.fetchers.users.fetch_follower_members) – 
- [**fetch_following_members**](#lboxdlib.fetchers.users.fetch_following_members) – 
- [**users_from_review**](#lboxdlib.fetchers.users.users_from_review) – 

##### `lboxdlib.fetchers.users.determine_pronouns_for_users`

```python
determine_pronouns_for_users(session, user_list_url, *, user_start=1, user_pages=None, activity_pages=20, verbose=False)
```

Fetch users and establish their pronouns from their own activity feeds.

Only conservative Letterboxd activity templates tied to the actor are used.
Review/comment prose does not count as evidence. Existing pronouns on a
``UserSummary`` are preserved and combined with activity evidence.

Review-like hydration is disabled because it is unrelated to pronoun
detection and would add unnecessary metadata requests.

##### `lboxdlib.fetchers.users.diff_members`

```python
diff_members(ls1, ls2, group=None, session=None)
```

Return member slugs unique to each of two member collections.

##### `lboxdlib.fetchers.users.diff_users`

```python
diff_users = diff_members
```

##### `lboxdlib.fetchers.users.fetch_follower_members`

```python
fetch_follower_members = fetch_follower_users
```

##### `lboxdlib.fetchers.users.fetch_follower_users`

```python
fetch_follower_users(session, *, username=None, start=1, pages=None, verbose=False)
```

Fetch followers of ``username`` or of the signed-in user.

##### `lboxdlib.fetchers.users.fetch_following_members`

```python
fetch_following_members = fetch_following_users
```

##### `lboxdlib.fetchers.users.fetch_following_users`

```python
fetch_following_users(session, *, username=None, start=1, pages=None, verbose=False)
```

Fetch users followed by ``username`` or by the signed-in user.

##### `lboxdlib.fetchers.users.fetch_members`

```python
fetch_members(session, url, *, start=1, pages=None, verbose=False)
```

Member-vocabulary alias for :func:`fetch_users`.

##### `lboxdlib.fetchers.users.fetch_users`

```python
fetch_users(session, url, *, start=1, pages=None, verbose=False)
```

Fetch paginated Letterboxd member pages and return UserSummary objects.

##### `lboxdlib.fetchers.users.members_from_review`

```python
members_from_review(session, reviews)
```

Collect members who liked the supplied reviews.

##### `lboxdlib.fetchers.users.users_from_review`

```python
users_from_review = members_from_review
```

### `lboxdlib.lists`

Stable public list and film-hydration API.

Most callers should import the list/hydration objects either from this facade:

    from lboxdlib.lists import FilmHydrator, ListManager, hydrate_lids

or directly from the package root:

    from lboxdlib import FilmHydrator, ListManager, hydrate_lids

**Modules:**

- [**hydration**](#lboxdlib.lists.hydration) – film_hydrator.py
- [**manager**](#lboxdlib.lists.manager) – Letterboxd List Management Module

**Classes:**

- [**FilmHydrator**](#lboxdlib.lists.FilmHydrator) – Hydrate bare Letterboxd film lids into fuller FilmSummary records.
- [**HydrationResult**](#lboxdlib.lists.HydrationResult) – Result for one hydration batch.
- [**ListManager**](#lboxdlib.lists.ListManager) – Manage Letterboxd lists of a logged-in user.

**Functions:**

- [**chunked**](#lboxdlib.lists.chunked) – Yield chunks of size ``size`` from ``items``.
- [**hydrate_lids**](#lboxdlib.lists.hydrate_lids) – Convenience function matching the desired high-level API:

**Attributes:**

- [**DEFAULT_GENERATOR_LIST_SLUG**](#lboxdlib.lists.DEFAULT_GENERATOR_LIST_SLUG) – 
- [**DEFAULT_MAX_BATCH_SIZE**](#lboxdlib.lists.DEFAULT_MAX_BATCH_SIZE) – 

#### `lboxdlib.lists.DEFAULT_GENERATOR_LIST_SLUG`

```python
DEFAULT_GENERATOR_LIST_SLUG = 'generator-1'
```

#### `lboxdlib.lists.DEFAULT_MAX_BATCH_SIZE`

```python
DEFAULT_MAX_BATCH_SIZE = 11
```

#### `lboxdlib.lists.FilmHydrator`

```python
FilmHydrator(list_manager, *, generator_list_slug=DEFAULT_GENERATOR_LIST_SLUG, max_batch_size=DEFAULT_MAX_BATCH_SIZE, cleanup=True)
```

Hydrate bare Letterboxd film lids into fuller FilmSummary records.

<details class="workflow" open markdown="1">
<summary>Workflow</summary>

1. Add up to ``max_batch_size`` lids to the generator list.
2. Parse the returned ListResponse.
3. Treat previewEntries[0] as the permanent placeholder.
4. Return previewEntries[1:1 + added_count] as FilmSummary objects.
5. Remove only the newly-added entries from the generator list.

</details>

The lid is treated as an opaque, case-sensitive alphanumeric string. This
module deliberately does not coerce, strip, lowercase, or dedupe lids.

**Functions:**

- [**hydrate_lid_batch**](#lboxdlib.lists.FilmHydrator.hydrate_lid_batch) – Hydrate one batch of film lids.
- [**hydrate_lids**](#lboxdlib.lists.FilmHydrator.hydrate_lids) – Hydrate bare Letterboxd film lids.
- [**hydrate_search_films**](#lboxdlib.lists.FilmHydrator.hydrate_search_films) – Hydrate objects/dicts that expose a lid.

**Attributes:**

- [**cleanup**](#lboxdlib.lists.FilmHydrator.cleanup) – 
- [**generator_list_slug**](#lboxdlib.lists.FilmHydrator.generator_list_slug) – 
- [**list_manager**](#lboxdlib.lists.FilmHydrator.list_manager) – 
- [**max_batch_size**](#lboxdlib.lists.FilmHydrator.max_batch_size) – 
- [**placeholder_film**](#lboxdlib.lists.FilmHydrator.placeholder_film) (<code>[Optional](#typing.Optional)[[FilmSummary](#lboxdlib.models.typedefs.FilmSummary)]</code>) – 

##### `lboxdlib.lists.FilmHydrator.cleanup`

```python
cleanup = cleanup
```

##### `lboxdlib.lists.FilmHydrator.generator_list_slug`

```python
generator_list_slug = generator_list_slug
```

##### `lboxdlib.lists.FilmHydrator.hydrate_lid_batch`

```python
hydrate_lid_batch(lids, *, cleanup=None)
```

Hydrate one batch of film lids.

This method enforces max_batch_size. Use hydrate_lids() for automatic
chunking.

##### `lboxdlib.lists.FilmHydrator.hydrate_lids`

```python
hydrate_lids(lids, *, cleanup=None)
```

Hydrate bare Letterboxd film lids.

The returned FilmSummary list follows the order represented in each
generator-list response. Input lids are not deduped or normalized.

##### `lboxdlib.lists.FilmHydrator.hydrate_search_films`

```python
hydrate_search_films(films, *, cleanup=None)
```

Hydrate objects/dicts that expose a lid.

<details class="accepts" open markdown="1">
<summary>Accepts</summary>

- objects with a .lid attribute
- dictionaries with a "lid" key

</details>

Raw lids should usually be passed directly to hydrate_lids().

##### `lboxdlib.lists.FilmHydrator.list_manager`

```python
list_manager = list_manager
```

##### `lboxdlib.lists.FilmHydrator.max_batch_size`

```python
max_batch_size = max_batch_size
```

##### `lboxdlib.lists.FilmHydrator.placeholder_film`

```python
placeholder_film: Optional[FilmSummary] = None
```

#### `lboxdlib.lists.HydrationResult`

```python
HydrationResult(hydrated, added_lids, cleanup_positions, raw_response)
```

Result for one hydration batch.

<details class="hydrated" open markdown="1">
<summary>hydrated</summary>

Full FilmSummary records extracted from the generator list response.

</details>

<details class="added_lids" open markdown="1">
<summary>added_lids</summary>

Letterboxd film lids that were added to the generator list.

</details>

<details class="cleanup_positions" open markdown="1">
<summary>cleanup_positions</summary>

Positions requested for cleanup. These are descending and never include
position 0.

</details>

<details class="raw_response" open markdown="1">
<summary>raw_response</summary>

Raw response from list_manager.batch_add().

</details>

**Attributes:**

- [**added_lids**](#lboxdlib.lists.HydrationResult.added_lids) (<code>[List](#typing.List)[[str](#str)]</code>) – 
- [**cleanup_positions**](#lboxdlib.lists.HydrationResult.cleanup_positions) (<code>[List](#typing.List)[[int](#int)]</code>) – 
- [**hydrated**](#lboxdlib.lists.HydrationResult.hydrated) (<code>[List](#typing.List)[[FilmSummary](#lboxdlib.models.typedefs.FilmSummary)]</code>) – 
- [**raw_response**](#lboxdlib.lists.HydrationResult.raw_response) (<code>[dict](#dict)</code>) – 

##### `lboxdlib.lists.HydrationResult.added_lids`

```python
added_lids: List[str]
```

##### `lboxdlib.lists.HydrationResult.cleanup_positions`

```python
cleanup_positions: List[int]
```

##### `lboxdlib.lists.HydrationResult.hydrated`

```python
hydrated: List[FilmSummary]
```

##### `lboxdlib.lists.HydrationResult.raw_response`

```python
raw_response: dict
```

#### `lboxdlib.lists.ListManager`

```python
ListManager(session)
```

Manage Letterboxd lists of a logged-in user.

Provides methods to list all lists, check film membership,
add/remove films, reorder films, fetch list details, and keep a
URL-keyed cache of the user's lists synchronized with mutations.

self.map is keyed by canonical list URL:

    {
        "https://letterboxd.com/{username}/list/{list_slug}/": {
            ...
        }
    }

**Functions:**

- [**add_film_to_list**](#lboxdlib.lists.ListManager.add_film_to_list) – Add a film to a list using Letterboxd's /s/add-film-to-list endpoint.
- [**batch_add**](#lboxdlib.lists.ListManager.batch_add) – Add multiple films to a list.
- [**batch_operation**](#lboxdlib.lists.ListManager.batch_operation) – Apply a batch of list operations to a Letterboxd list.
- [**batch_remove**](#lboxdlib.lists.ListManager.batch_remove) – Remove multiple films from a list.
- [**create_list**](#lboxdlib.lists.ListManager.create_list) – Create a new Letterboxd list from scratch.
- [**create_list_with_lid_list**](#lboxdlib.lists.ListManager.create_list_with_lid_list) – 
- [**get_all_lists**](#lboxdlib.lists.ListManager.get_all_lists) – Retrieve all public and private lists for the logged-in user.
- [**get_film_data_from_list**](#lboxdlib.lists.ListManager.get_film_data_from_list) – Fetch a list page and return the film's current list position plus list lid.
- [**get_film_memberships**](#lboxdlib.lists.ListManager.get_film_memberships) – Fetch list membership info for a specific film.
- [**get_list_from_map**](#lboxdlib.lists.ListManager.get_list_from_map) – Return a cached list record by canonical list URL.
- [**get_list_lid**](#lboxdlib.lists.ListManager.get_list_lid) – Resolve the internal Letterboxd list identifier, lid, for a list slug.
- [**move_film_in_list**](#lboxdlib.lists.ListManager.move_film_in_list) – Move a film within a list from one 0-based position to another.
- [**refresh_list_in_map**](#lboxdlib.lists.ListManager.refresh_list_in_map) – Refresh one list and store it in self.map using its canonical URL as the key.
- [**refresh_lists_map**](#lboxdlib.lists.ListManager.refresh_lists_map) – Refresh the top-level list map from Letterboxd.
- [**remove_film_from_list**](#lboxdlib.lists.ListManager.remove_film_from_list) – Remove a film from a list.
- [**remove_film_from_list_by_id**](#lboxdlib.lists.ListManager.remove_film_from_list_by_id) – Remove a film from a list using the numeric Letterboxd list ID.
- [**toggle_film_in_list**](#lboxdlib.lists.ListManager.toggle_film_in_list) – Toggle membership.

**Attributes:**

- [**map**](#lboxdlib.lists.ListManager.map) – 
- [**session**](#lboxdlib.lists.ListManager.session) – 
- [**username**](#lboxdlib.lists.ListManager.username) (<code>[str](#str)</code>) – Return the logged-in username, fetched once.

##### `lboxdlib.lists.ListManager.add_film_to_list`

```python
add_film_to_list(list_id, filmId)
```

Add a film to a list using Letterboxd's /s/add-film-to-list endpoint.

The list identifier comes first for consistency with other list operations.

After success, refresh the affected cached list if its slug can be found.

##### `lboxdlib.lists.ListManager.batch_add`

```python
batch_add(list_slug, lids)
```

Add multiple films to a list.

The list identifier comes first.

Example:

    batch_add("my-list", lids=["G5v2", "sDAi"])

The PATCH list API expects ADD commands to use the Letterboxd list-film
identifier in the "film" field, matching:

    {"action": "ADD", "film": "G5v2"}

##### `lboxdlib.lists.ListManager.batch_operation`

```python
batch_operation(list_slug, entries)
```

Apply a batch of list operations to a Letterboxd list.

The list identifier comes first for consistency with add/remove/move.

entries should be a list of command dicts, for example:

    [
        {"action": "UPDATE", "position": 0, "newPosition": 1},
        {"action": "DELETE", "position": 10},
        {"action": "ADD", "film": "G5v2"},
    ]

Returns the JSON response from the PATCH request.

After success, refreshes the affected cached list.

##### `lboxdlib.lists.ListManager.batch_remove`

```python
batch_remove(list_slug, *, positions=None, filmIds=None)
```

Remove multiple films from a list.

The list identifier comes first.

You may remove by known 0-based positions:

    batch_remove("my-list", positions=[10, 11, 12])

Or by numeric filmIds:

    batch_remove("my-list", filmIds=[682535, 123456])

Provide either positions or filmIds, not both.

DELETE commands require positions, so removing by filmIds first resolves
each film's current position from the cached/fetched list data.

##### `lboxdlib.lists.ListManager.create_list`

```python
create_list(name, entries, *, published=False, share_policy='You', ranked=False, description='', tags=None)
```

Create a new Letterboxd list from scratch.

Uses:

    POST /api/v0/lists

Payload shape:

    {
        "published": false,
        "name": "test list",
        "sharePolicy": "You",
        "ranked": false,
        "description": "fear",
        "tags": ["adfa"],
        "entries": [
            {"film": "G5v2", "action": "ADD"}
        ]
    }

entries must contain at least one command.

<details class="share_policy-must-be-one-of" open markdown="1">
<summary>share_policy must be one of</summary>

"You", "Anyone", "Friends"

</details>

After success, refreshes the top-level list map.

##### `lboxdlib.lists.ListManager.create_list_with_lid_list`

```python
create_list_with_lid_list(name, lids, *, published=False, share_policy='You', ranked=False, description='', tags=None)
```

##### `lboxdlib.lists.ListManager.get_all_lists`

```python
get_all_lists()
```

Retrieve all public and private lists for the logged-in user.

**Returns:**

- <code>[Tuple](#typing.Tuple)[[List](#typing.List)[[Dict](#typing.Dict)], [List](#typing.List)[[Dict](#typing.Dict)]]</code> – (public_lists, private_lists)

<details class="each-list-is-a-dict-with-keys-such-as" open markdown="1">
<summary>Each list is a dict with keys such as</summary>

id, name, description, filmCount, slug, etc.

</details>

##### `lboxdlib.lists.ListManager.get_film_data_from_list`

```python
get_film_data_from_list(list_slug, filmId)
```

Fetch a list page and return the film's current list position plus list lid.

Returns:

    {
        "index": 0-based index if found, otherwise -1,
        "lid": list lid if found, otherwise None
    }

This mirrors the working JS getFilmDataFromList(listUrl, filmId).

##### `lboxdlib.lists.ListManager.get_film_memberships`

```python
get_film_memberships(filmId)
```

Fetch list membership info for a specific film.

<details class="returns-a-dict-with-keys" open markdown="1">
<summary>Returns a dict with keys</summary>

csrf, publicLists, privateLists

</details>

Each list entry includes a 'position' key, null if the film is not in list.

##### `lboxdlib.lists.ListManager.get_list_from_map`

```python
get_list_from_map(list_url)
```

Return a cached list record by canonical list URL.

##### `lboxdlib.lists.ListManager.get_list_lid`

```python
get_list_lid(list_slug, *, username=None, force_refresh=False)
```

Resolve the internal Letterboxd list identifier, lid, for a list slug.

If username is omitted, resolves one of the signed-in user's own lists.

If username is provided, resolves another user's public list:

    get_list_lid("some-list-slug", username="otheruser")

This is the identifier required for:

    PATCH /api/v0/list/{lid}

<details class="note" open markdown="1">
<summary>Note</summary>

Fetching another user's list lid may work for reading/copying metadata,
but PATCH operations should generally only be expected to work for lists
owned by the authenticated account.

</details>

##### `lboxdlib.lists.ListManager.map`

```python
map = {}
```

##### `lboxdlib.lists.ListManager.move_film_in_list`

```python
move_film_in_list(list_slug, start, new)
```

Move a film within a list from one 0-based position to another.

The list identifier comes first.

##### `lboxdlib.lists.ListManager.refresh_list_in_map`

```python
refresh_list_in_map(list_slug)
```

Refresh one list and store it in self.map using its canonical URL as the key.

##### `lboxdlib.lists.ListManager.refresh_lists_map`

```python
refresh_lists_map()
```

Refresh the top-level list map from Letterboxd.

Keys are canonical list URLs.
Values are the raw Letterboxd list dicts plus normalized metadata.

This does not fully load each list's films. It only stores the list
records returned by /s/load-lists. Use refresh_list_in_map() to load
one list's page and film entries.

##### `lboxdlib.lists.ListManager.remove_film_from_list`

```python
remove_film_from_list(list_slug, *, filmId=None, position=None)
```

Remove a film from a list.

The list identifier comes first.

You may remove by known 0-based position:

    remove_film_from_list("my-list", position=10)

Or by numeric filmId:

    remove_film_from_list("my-list", filmId=682535)

DELETE commands require a 0-based position, so removing by filmId first
resolves the film's current position from the list page.

##### `lboxdlib.lists.ListManager.remove_film_from_list_by_id`

```python
remove_film_from_list_by_id(list_id, filmId)
```

Remove a film from a list using the numeric Letterboxd list ID.

The list identifier comes first.

Resolves the list slug from the cached map.

##### `lboxdlib.lists.ListManager.session`

```python
session = session
```

##### `lboxdlib.lists.ListManager.toggle_film_in_list`

```python
toggle_film_in_list(list_id, filmId)
```

Toggle membership.

The list identifier comes first.

If the film is in the list, remove it.
If the film is not in the list, add it.

The affected list is refreshed by the underlying add/remove method.

##### `lboxdlib.lists.ListManager.username`

```python
username: str
```

Return the logged-in username, fetched once.

#### `lboxdlib.lists.chunked`

```python
chunked(items, size)
```

Yield chunks of size ``size`` from ``items``.

#### `lboxdlib.lists.hydrate_lids`

```python
hydrate_lids(film_hydrator, lids, *, cleanup=None, serial=False)
```

Convenience function matching the desired high-level API:

    hydrate_lids(film_hydrator, lids) -> list[FilmSummary]
    hydrate_lids(film_hydrator, lids, serial=True) -> list[dict]

#### `lboxdlib.lists.hydration`

film_hydrator.py

Hydrate bare Letterboxd film lids into FilmSummary records by temporarily
adding them to a dedicated generator list.

<details class="expected-setup" open markdown="1">
<summary>Expected setup</summary>

- A Letterboxd list exists with slug "generator" unless overridden.
- The generator list has a permanent placeholder film at position 0.
- Position 0 is never deleted.
- Up to 11 films are added per hydration batch, because the list API
  response provides up to 12 previewEntries including the placeholder.

</details>

<details class="this-module-assumes" open markdown="1">
<summary>This module assumes</summary>

- list_manager.batch_add(list_slug, lids=[...]) exists.
- list_manager.batch_remove(list_slug, positions=[...]) exists.
- batch_add returns a list API payload containing data.previewEntries.
- typedefs.py defines ListResponse and FilmSummary.

</details>

**Classes:**

- [**FilmHydrator**](#lboxdlib.lists.hydration.FilmHydrator) – Hydrate bare Letterboxd film lids into fuller FilmSummary records.
- [**HydrationResult**](#lboxdlib.lists.hydration.HydrationResult) – Result for one hydration batch.

**Functions:**

- [**chunked**](#lboxdlib.lists.hydration.chunked) – Yield chunks of size ``size`` from ``items``.
- [**hydrate_lids**](#lboxdlib.lists.hydration.hydrate_lids) – Convenience function matching the desired high-level API:

**Attributes:**

- [**DEFAULT_GENERATOR_LIST_SLUG**](#lboxdlib.lists.hydration.DEFAULT_GENERATOR_LIST_SLUG) – 
- [**DEFAULT_MAX_BATCH_SIZE**](#lboxdlib.lists.hydration.DEFAULT_MAX_BATCH_SIZE) – 

##### `lboxdlib.lists.hydration.DEFAULT_GENERATOR_LIST_SLUG`

```python
DEFAULT_GENERATOR_LIST_SLUG = 'generator-1'
```

##### `lboxdlib.lists.hydration.DEFAULT_MAX_BATCH_SIZE`

```python
DEFAULT_MAX_BATCH_SIZE = 11
```

##### `lboxdlib.lists.hydration.FilmHydrator`

```python
FilmHydrator(list_manager, *, generator_list_slug=DEFAULT_GENERATOR_LIST_SLUG, max_batch_size=DEFAULT_MAX_BATCH_SIZE, cleanup=True)
```

Hydrate bare Letterboxd film lids into fuller FilmSummary records.

<details class="workflow" open markdown="1">
<summary>Workflow</summary>

1. Add up to ``max_batch_size`` lids to the generator list.
2. Parse the returned ListResponse.
3. Treat previewEntries[0] as the permanent placeholder.
4. Return previewEntries[1:1 + added_count] as FilmSummary objects.
5. Remove only the newly-added entries from the generator list.

</details>

The lid is treated as an opaque, case-sensitive alphanumeric string. This
module deliberately does not coerce, strip, lowercase, or dedupe lids.

**Functions:**

- [**hydrate_lid_batch**](#lboxdlib.lists.hydration.FilmHydrator.hydrate_lid_batch) – Hydrate one batch of film lids.
- [**hydrate_lids**](#lboxdlib.lists.hydration.FilmHydrator.hydrate_lids) – Hydrate bare Letterboxd film lids.
- [**hydrate_search_films**](#lboxdlib.lists.hydration.FilmHydrator.hydrate_search_films) – Hydrate objects/dicts that expose a lid.

**Attributes:**

- [**cleanup**](#lboxdlib.lists.hydration.FilmHydrator.cleanup) – 
- [**generator_list_slug**](#lboxdlib.lists.hydration.FilmHydrator.generator_list_slug) – 
- [**list_manager**](#lboxdlib.lists.hydration.FilmHydrator.list_manager) – 
- [**max_batch_size**](#lboxdlib.lists.hydration.FilmHydrator.max_batch_size) – 
- [**placeholder_film**](#lboxdlib.lists.hydration.FilmHydrator.placeholder_film) (<code>[Optional](#typing.Optional)[[FilmSummary](#lboxdlib.models.typedefs.FilmSummary)]</code>) – 

###### `lboxdlib.lists.hydration.FilmHydrator.cleanup`

```python
cleanup = cleanup
```

###### `lboxdlib.lists.hydration.FilmHydrator.generator_list_slug`

```python
generator_list_slug = generator_list_slug
```

###### `lboxdlib.lists.hydration.FilmHydrator.hydrate_lid_batch`

```python
hydrate_lid_batch(lids, *, cleanup=None)
```

Hydrate one batch of film lids.

This method enforces max_batch_size. Use hydrate_lids() for automatic
chunking.

###### `lboxdlib.lists.hydration.FilmHydrator.hydrate_lids`

```python
hydrate_lids(lids, *, cleanup=None)
```

Hydrate bare Letterboxd film lids.

The returned FilmSummary list follows the order represented in each
generator-list response. Input lids are not deduped or normalized.

###### `lboxdlib.lists.hydration.FilmHydrator.hydrate_search_films`

```python
hydrate_search_films(films, *, cleanup=None)
```

Hydrate objects/dicts that expose a lid.

<details class="accepts" open markdown="1">
<summary>Accepts</summary>

- objects with a .lid attribute
- dictionaries with a "lid" key

</details>

Raw lids should usually be passed directly to hydrate_lids().

###### `lboxdlib.lists.hydration.FilmHydrator.list_manager`

```python
list_manager = list_manager
```

###### `lboxdlib.lists.hydration.FilmHydrator.max_batch_size`

```python
max_batch_size = max_batch_size
```

###### `lboxdlib.lists.hydration.FilmHydrator.placeholder_film`

```python
placeholder_film: Optional[FilmSummary] = None
```

##### `lboxdlib.lists.hydration.HydrationResult`

```python
HydrationResult(hydrated, added_lids, cleanup_positions, raw_response)
```

Result for one hydration batch.

<details class="hydrated" open markdown="1">
<summary>hydrated</summary>

Full FilmSummary records extracted from the generator list response.

</details>

<details class="added_lids" open markdown="1">
<summary>added_lids</summary>

Letterboxd film lids that were added to the generator list.

</details>

<details class="cleanup_positions" open markdown="1">
<summary>cleanup_positions</summary>

Positions requested for cleanup. These are descending and never include
position 0.

</details>

<details class="raw_response" open markdown="1">
<summary>raw_response</summary>

Raw response from list_manager.batch_add().

</details>

**Attributes:**

- [**added_lids**](#lboxdlib.lists.hydration.HydrationResult.added_lids) (<code>[List](#typing.List)[[str](#str)]</code>) – 
- [**cleanup_positions**](#lboxdlib.lists.hydration.HydrationResult.cleanup_positions) (<code>[List](#typing.List)[[int](#int)]</code>) – 
- [**hydrated**](#lboxdlib.lists.hydration.HydrationResult.hydrated) (<code>[List](#typing.List)[[FilmSummary](#lboxdlib.models.typedefs.FilmSummary)]</code>) – 
- [**raw_response**](#lboxdlib.lists.hydration.HydrationResult.raw_response) (<code>[dict](#dict)</code>) – 

###### `lboxdlib.lists.hydration.HydrationResult.added_lids`

```python
added_lids: List[str]
```

###### `lboxdlib.lists.hydration.HydrationResult.cleanup_positions`

```python
cleanup_positions: List[int]
```

###### `lboxdlib.lists.hydration.HydrationResult.hydrated`

```python
hydrated: List[FilmSummary]
```

###### `lboxdlib.lists.hydration.HydrationResult.raw_response`

```python
raw_response: dict
```

##### `lboxdlib.lists.hydration.chunked`

```python
chunked(items, size)
```

Yield chunks of size ``size`` from ``items``.

##### `lboxdlib.lists.hydration.hydrate_lids`

```python
hydrate_lids(film_hydrator, lids, *, cleanup=None, serial=False)
```

Convenience function matching the desired high-level API:

    hydrate_lids(film_hydrator, lids) -> list[FilmSummary]
    hydrate_lids(film_hydrator, lids, serial=True) -> list[dict]

#### `lboxdlib.lists.manager`

Letterboxd List Management Module

Uses an authenticated curl-cffi session and the provided auth utilities.

**Classes:**

- [**ListManager**](#lboxdlib.lists.manager.ListManager) – Manage Letterboxd lists of a logged-in user.

**Attributes:**

- [**BASE_URL**](#lboxdlib.lists.manager.BASE_URL) – 

##### `lboxdlib.lists.manager.BASE_URL`

```python
BASE_URL = 'https://letterboxd.com'
```

##### `lboxdlib.lists.manager.ListManager`

```python
ListManager(session)
```

Manage Letterboxd lists of a logged-in user.

Provides methods to list all lists, check film membership,
add/remove films, reorder films, fetch list details, and keep a
URL-keyed cache of the user's lists synchronized with mutations.

self.map is keyed by canonical list URL:

    {
        "https://letterboxd.com/{username}/list/{list_slug}/": {
            ...
        }
    }

**Functions:**

- [**add_film_to_list**](#lboxdlib.lists.manager.ListManager.add_film_to_list) – Add a film to a list using Letterboxd's /s/add-film-to-list endpoint.
- [**batch_add**](#lboxdlib.lists.manager.ListManager.batch_add) – Add multiple films to a list.
- [**batch_operation**](#lboxdlib.lists.manager.ListManager.batch_operation) – Apply a batch of list operations to a Letterboxd list.
- [**batch_remove**](#lboxdlib.lists.manager.ListManager.batch_remove) – Remove multiple films from a list.
- [**create_list**](#lboxdlib.lists.manager.ListManager.create_list) – Create a new Letterboxd list from scratch.
- [**create_list_with_lid_list**](#lboxdlib.lists.manager.ListManager.create_list_with_lid_list) – 
- [**get_all_lists**](#lboxdlib.lists.manager.ListManager.get_all_lists) – Retrieve all public and private lists for the logged-in user.
- [**get_film_data_from_list**](#lboxdlib.lists.manager.ListManager.get_film_data_from_list) – Fetch a list page and return the film's current list position plus list lid.
- [**get_film_memberships**](#lboxdlib.lists.manager.ListManager.get_film_memberships) – Fetch list membership info for a specific film.
- [**get_list_from_map**](#lboxdlib.lists.manager.ListManager.get_list_from_map) – Return a cached list record by canonical list URL.
- [**get_list_lid**](#lboxdlib.lists.manager.ListManager.get_list_lid) – Resolve the internal Letterboxd list identifier, lid, for a list slug.
- [**move_film_in_list**](#lboxdlib.lists.manager.ListManager.move_film_in_list) – Move a film within a list from one 0-based position to another.
- [**refresh_list_in_map**](#lboxdlib.lists.manager.ListManager.refresh_list_in_map) – Refresh one list and store it in self.map using its canonical URL as the key.
- [**refresh_lists_map**](#lboxdlib.lists.manager.ListManager.refresh_lists_map) – Refresh the top-level list map from Letterboxd.
- [**remove_film_from_list**](#lboxdlib.lists.manager.ListManager.remove_film_from_list) – Remove a film from a list.
- [**remove_film_from_list_by_id**](#lboxdlib.lists.manager.ListManager.remove_film_from_list_by_id) – Remove a film from a list using the numeric Letterboxd list ID.
- [**toggle_film_in_list**](#lboxdlib.lists.manager.ListManager.toggle_film_in_list) – Toggle membership.

**Attributes:**

- [**map**](#lboxdlib.lists.manager.ListManager.map) – 
- [**session**](#lboxdlib.lists.manager.ListManager.session) – 
- [**username**](#lboxdlib.lists.manager.ListManager.username) (<code>[str](#str)</code>) – Return the logged-in username, fetched once.

###### `lboxdlib.lists.manager.ListManager.add_film_to_list`

```python
add_film_to_list(list_id, filmId)
```

Add a film to a list using Letterboxd's /s/add-film-to-list endpoint.

The list identifier comes first for consistency with other list operations.

After success, refresh the affected cached list if its slug can be found.

###### `lboxdlib.lists.manager.ListManager.batch_add`

```python
batch_add(list_slug, lids)
```

Add multiple films to a list.

The list identifier comes first.

Example:

    batch_add("my-list", lids=["G5v2", "sDAi"])

The PATCH list API expects ADD commands to use the Letterboxd list-film
identifier in the "film" field, matching:

    {"action": "ADD", "film": "G5v2"}

###### `lboxdlib.lists.manager.ListManager.batch_operation`

```python
batch_operation(list_slug, entries)
```

Apply a batch of list operations to a Letterboxd list.

The list identifier comes first for consistency with add/remove/move.

entries should be a list of command dicts, for example:

    [
        {"action": "UPDATE", "position": 0, "newPosition": 1},
        {"action": "DELETE", "position": 10},
        {"action": "ADD", "film": "G5v2"},
    ]

Returns the JSON response from the PATCH request.

After success, refreshes the affected cached list.

###### `lboxdlib.lists.manager.ListManager.batch_remove`

```python
batch_remove(list_slug, *, positions=None, filmIds=None)
```

Remove multiple films from a list.

The list identifier comes first.

You may remove by known 0-based positions:

    batch_remove("my-list", positions=[10, 11, 12])

Or by numeric filmIds:

    batch_remove("my-list", filmIds=[682535, 123456])

Provide either positions or filmIds, not both.

DELETE commands require positions, so removing by filmIds first resolves
each film's current position from the cached/fetched list data.

###### `lboxdlib.lists.manager.ListManager.create_list`

```python
create_list(name, entries, *, published=False, share_policy='You', ranked=False, description='', tags=None)
```

Create a new Letterboxd list from scratch.

Uses:

    POST /api/v0/lists

Payload shape:

    {
        "published": false,
        "name": "test list",
        "sharePolicy": "You",
        "ranked": false,
        "description": "fear",
        "tags": ["adfa"],
        "entries": [
            {"film": "G5v2", "action": "ADD"}
        ]
    }

entries must contain at least one command.

<details class="share_policy-must-be-one-of" open markdown="1">
<summary>share_policy must be one of</summary>

"You", "Anyone", "Friends"

</details>

After success, refreshes the top-level list map.

###### `lboxdlib.lists.manager.ListManager.create_list_with_lid_list`

```python
create_list_with_lid_list(name, lids, *, published=False, share_policy='You', ranked=False, description='', tags=None)
```

###### `lboxdlib.lists.manager.ListManager.get_all_lists`

```python
get_all_lists()
```

Retrieve all public and private lists for the logged-in user.

**Returns:**

- <code>[Tuple](#typing.Tuple)[[List](#typing.List)[[Dict](#typing.Dict)], [List](#typing.List)[[Dict](#typing.Dict)]]</code> – (public_lists, private_lists)

<details class="each-list-is-a-dict-with-keys-such-as" open markdown="1">
<summary>Each list is a dict with keys such as</summary>

id, name, description, filmCount, slug, etc.

</details>

###### `lboxdlib.lists.manager.ListManager.get_film_data_from_list`

```python
get_film_data_from_list(list_slug, filmId)
```

Fetch a list page and return the film's current list position plus list lid.

Returns:

    {
        "index": 0-based index if found, otherwise -1,
        "lid": list lid if found, otherwise None
    }

This mirrors the working JS getFilmDataFromList(listUrl, filmId).

###### `lboxdlib.lists.manager.ListManager.get_film_memberships`

```python
get_film_memberships(filmId)
```

Fetch list membership info for a specific film.

<details class="returns-a-dict-with-keys" open markdown="1">
<summary>Returns a dict with keys</summary>

csrf, publicLists, privateLists

</details>

Each list entry includes a 'position' key, null if the film is not in list.

###### `lboxdlib.lists.manager.ListManager.get_list_from_map`

```python
get_list_from_map(list_url)
```

Return a cached list record by canonical list URL.

###### `lboxdlib.lists.manager.ListManager.get_list_lid`

```python
get_list_lid(list_slug, *, username=None, force_refresh=False)
```

Resolve the internal Letterboxd list identifier, lid, for a list slug.

If username is omitted, resolves one of the signed-in user's own lists.

If username is provided, resolves another user's public list:

    get_list_lid("some-list-slug", username="otheruser")

This is the identifier required for:

    PATCH /api/v0/list/{lid}

<details class="note" open markdown="1">
<summary>Note</summary>

Fetching another user's list lid may work for reading/copying metadata,
but PATCH operations should generally only be expected to work for lists
owned by the authenticated account.

</details>

###### `lboxdlib.lists.manager.ListManager.map`

```python
map = {}
```

###### `lboxdlib.lists.manager.ListManager.move_film_in_list`

```python
move_film_in_list(list_slug, start, new)
```

Move a film within a list from one 0-based position to another.

The list identifier comes first.

###### `lboxdlib.lists.manager.ListManager.refresh_list_in_map`

```python
refresh_list_in_map(list_slug)
```

Refresh one list and store it in self.map using its canonical URL as the key.

###### `lboxdlib.lists.manager.ListManager.refresh_lists_map`

```python
refresh_lists_map()
```

Refresh the top-level list map from Letterboxd.

Keys are canonical list URLs.
Values are the raw Letterboxd list dicts plus normalized metadata.

This does not fully load each list's films. It only stores the list
records returned by /s/load-lists. Use refresh_list_in_map() to load
one list's page and film entries.

###### `lboxdlib.lists.manager.ListManager.remove_film_from_list`

```python
remove_film_from_list(list_slug, *, filmId=None, position=None)
```

Remove a film from a list.

The list identifier comes first.

You may remove by known 0-based position:

    remove_film_from_list("my-list", position=10)

Or by numeric filmId:

    remove_film_from_list("my-list", filmId=682535)

DELETE commands require a 0-based position, so removing by filmId first
resolves the film's current position from the list page.

###### `lboxdlib.lists.manager.ListManager.remove_film_from_list_by_id`

```python
remove_film_from_list_by_id(list_id, filmId)
```

Remove a film from a list using the numeric Letterboxd list ID.

The list identifier comes first.

Resolves the list slug from the cached map.

###### `lboxdlib.lists.manager.ListManager.session`

```python
session = session
```

###### `lboxdlib.lists.manager.ListManager.toggle_film_in_list`

```python
toggle_film_in_list(list_id, filmId)
```

Toggle membership.

The list identifier comes first.

If the film is in the list, remove it.
If the film is not in the list, add it.

The affected list is refreshed by the underlying add/remove method.

###### `lboxdlib.lists.manager.ListManager.username`

```python
username: str
```

Return the logged-in username, fetched once.

### `lboxdlib.models`

Domain/result models used throughout lboxdlib.

**Modules:**

- [**comments**](#lboxdlib.models.comments) – Models for Letterboxd review comments and comment-list responses.
- [**tags**](#lboxdlib.models.tags) – Tag records shared by reviews and search results.
- [**typedefs**](#lboxdlib.models.typedefs) – 

**Classes:**

- [**BatchListOperationRequest**](#lboxdlib.models.BatchListOperationRequest) – 
- [**Comment**](#lboxdlib.models.Comment) – A Letterboxd review-comment record parsed from comment-list HTML.
- [**CommentCollection**](#lboxdlib.models.CommentCollection) – Collection metadata plus comment records from a snapshot or delta.
- [**CreateListRequest**](#lboxdlib.models.CreateListRequest) – 
- [**DiaryEntry**](#lboxdlib.models.DiaryEntry) – One diary viewing, with ratings on the original integer 1–10 scale.
- [**FilmSummary**](#lboxdlib.models.FilmSummary) – 
- [**Genre**](#lboxdlib.models.Genre) – 
- [**ImageSet**](#lboxdlib.models.ImageSet) – 
- [**ImageSize**](#lboxdlib.models.ImageSize) – 
- [**Link**](#lboxdlib.models.Link) – 
- [**ListCommand**](#lboxdlib.models.ListCommand) – 
- [**ListPreviewEntry**](#lboxdlib.models.ListPreviewEntry) – 
- [**ListRecord**](#lboxdlib.models.ListRecord) – 
- [**ListResponse**](#lboxdlib.models.ListResponse) – 
- [**MemberPosters**](#lboxdlib.models.MemberPosters) – 
- [**MemberPronoun**](#lboxdlib.models.MemberPronoun) – 
- [**MemberSummary**](#lboxdlib.models.MemberSummary) – 
- [**PersonSummary**](#lboxdlib.models.PersonSummary) – 
- [**ReviewSummary**](#lboxdlib.models.ReviewSummary) – 
- [**TagSummary**](#lboxdlib.models.TagSummary) – A Letterboxd tag link and its display label.

**Functions:**

- [**uid_from_poster**](#lboxdlib.models.uid_from_poster) – Extract a Letterboxd film uid from a hydrated FilmSummary poster payload.

**Attributes:**

- [**ListAction**](#lboxdlib.models.ListAction) – 
- [**SharePolicy**](#lboxdlib.models.SharePolicy) – 

#### `lboxdlib.models.BatchListOperationRequest`

```python
BatchListOperationRequest(entries)
```

**Functions:**

- [**from_dict**](#lboxdlib.models.BatchListOperationRequest.from_dict) – 
- [**to_dict**](#lboxdlib.models.BatchListOperationRequest.to_dict) – 

**Attributes:**

- [**entries**](#lboxdlib.models.BatchListOperationRequest.entries) (<code>[List](#typing.List)[[ListCommand](#lboxdlib.models.typedefs.ListCommand)]</code>) – 

##### `lboxdlib.models.BatchListOperationRequest.entries`

```python
entries: List[ListCommand]
```

##### `lboxdlib.models.BatchListOperationRequest.from_dict`

```python
from_dict(data)
```

##### `lboxdlib.models.BatchListOperationRequest.to_dict`

```python
to_dict()
```

#### `lboxdlib.models.Comment`

```python
Comment(commentId=None, username=None, displayName=None, avatarUrl=None, creationTimestamp=None, timestamp=None, createdAt=None, permalink=None, commentText=None, commentHtml=None, edited=False, deleted=False, deletedBy=None, editUrl=None, deleteUrl=None, undeleteUrl=None, fullTextUrl=None, editWindowExpiry=None)
```

A Letterboxd review-comment record parsed from comment-list HTML.

**Functions:**

- [**from_dict**](#lboxdlib.models.Comment.from_dict) – 
- [**to_dict**](#lboxdlib.models.Comment.to_dict) – 

**Attributes:**

- [**avatarUrl**](#lboxdlib.models.Comment.avatarUrl) (<code>[str](#str) | None</code>) – 
- [**commentHtml**](#lboxdlib.models.Comment.commentHtml) (<code>[str](#str) | None</code>) – 
- [**commentId**](#lboxdlib.models.Comment.commentId) (<code>[int](#int) | None</code>) – 
- [**commentText**](#lboxdlib.models.Comment.commentText) (<code>[str](#str) | None</code>) – 
- [**createdAt**](#lboxdlib.models.Comment.createdAt) (<code>[str](#str) | None</code>) – 
- [**creationTimestamp**](#lboxdlib.models.Comment.creationTimestamp) (<code>[int](#int) | None</code>) – 
- [**deleteUrl**](#lboxdlib.models.Comment.deleteUrl) (<code>[str](#str) | None</code>) – 
- [**deleted**](#lboxdlib.models.Comment.deleted) (<code>[bool](#bool)</code>) – 
- [**deletedBy**](#lboxdlib.models.Comment.deletedBy) (<code>[str](#str) | None</code>) – 
- [**displayName**](#lboxdlib.models.Comment.displayName) (<code>[str](#str) | None</code>) – 
- [**editUrl**](#lboxdlib.models.Comment.editUrl) (<code>[str](#str) | None</code>) – 
- [**editWindowExpiry**](#lboxdlib.models.Comment.editWindowExpiry) (<code>[int](#int) | None</code>) – 
- [**edited**](#lboxdlib.models.Comment.edited) (<code>[bool](#bool)</code>) – 
- [**fullTextUrl**](#lboxdlib.models.Comment.fullTextUrl) (<code>[str](#str) | None</code>) – 
- [**permalink**](#lboxdlib.models.Comment.permalink) (<code>[str](#str) | None</code>) – 
- [**timestamp**](#lboxdlib.models.Comment.timestamp) (<code>[int](#int) | None</code>) – 
- [**undeleteUrl**](#lboxdlib.models.Comment.undeleteUrl) (<code>[str](#str) | None</code>) – 
- [**username**](#lboxdlib.models.Comment.username) (<code>[str](#str) | None</code>) – 

##### `lboxdlib.models.Comment.avatarUrl`

```python
avatarUrl: str | None = None
```

##### `lboxdlib.models.Comment.commentHtml`

```python
commentHtml: str | None = None
```

##### `lboxdlib.models.Comment.commentId`

```python
commentId: int | None = None
```

##### `lboxdlib.models.Comment.commentText`

```python
commentText: str | None = None
```

##### `lboxdlib.models.Comment.createdAt`

```python
createdAt: str | None = None
```

##### `lboxdlib.models.Comment.creationTimestamp`

```python
creationTimestamp: int | None = None
```

##### `lboxdlib.models.Comment.deleteUrl`

```python
deleteUrl: str | None = None
```

##### `lboxdlib.models.Comment.deleted`

```python
deleted: bool = False
```

##### `lboxdlib.models.Comment.deletedBy`

```python
deletedBy: str | None = None
```

##### `lboxdlib.models.Comment.displayName`

```python
displayName: str | None = None
```

##### `lboxdlib.models.Comment.editUrl`

```python
editUrl: str | None = None
```

##### `lboxdlib.models.Comment.editWindowExpiry`

```python
editWindowExpiry: int | None = None
```

##### `lboxdlib.models.Comment.edited`

```python
edited: bool = False
```

##### `lboxdlib.models.Comment.from_dict`

```python
from_dict(data)
```

##### `lboxdlib.models.Comment.fullTextUrl`

```python
fullTextUrl: str | None = None
```

##### `lboxdlib.models.Comment.permalink`

```python
permalink: str | None = None
```

##### `lboxdlib.models.Comment.timestamp`

```python
timestamp: int | None = None
```

##### `lboxdlib.models.Comment.to_dict`

```python
to_dict()
```

##### `lboxdlib.models.Comment.undeleteUrl`

```python
undeleteUrl: str | None = None
```

##### `lboxdlib.models.Comment.username`

```python
username: str | None = None
```

#### `lboxdlib.models.CommentCollection`

```python
CommentCollection(commentableType=None, owner=None, numComments=None, timestamp=None, comments=list())
```

Collection metadata plus comment records from a snapshot or delta.

``numComments`` is Letterboxd's active-comment count. ``comments`` may also
contain deleted tombstones, so the two values are intentionally independent.
``timestamp`` is present on the observed full comments-section snapshot but
not on observed delta fragments.

**Functions:**

- [**from_dict**](#lboxdlib.models.CommentCollection.from_dict) – 
- [**to_dict**](#lboxdlib.models.CommentCollection.to_dict) – 

**Attributes:**

- [**commentableType**](#lboxdlib.models.CommentCollection.commentableType) (<code>[str](#str) | None</code>) – 
- [**comments**](#lboxdlib.models.CommentCollection.comments) (<code>[list](#list)[[Comment](#lboxdlib.models.comments.Comment)]</code>) – 
- [**numComments**](#lboxdlib.models.CommentCollection.numComments) (<code>[int](#int) | None</code>) – 
- [**owner**](#lboxdlib.models.CommentCollection.owner) (<code>[str](#str) | None</code>) – 
- [**timestamp**](#lboxdlib.models.CommentCollection.timestamp) (<code>[int](#int) | None</code>) – 

##### `lboxdlib.models.CommentCollection.commentableType`

```python
commentableType: str | None = None
```

##### `lboxdlib.models.CommentCollection.comments`

```python
comments: list[Comment] = field(default_factory=list)
```

##### `lboxdlib.models.CommentCollection.from_dict`

```python
from_dict(data)
```

##### `lboxdlib.models.CommentCollection.numComments`

```python
numComments: int | None = None
```

##### `lboxdlib.models.CommentCollection.owner`

```python
owner: str | None = None
```

##### `lboxdlib.models.CommentCollection.timestamp`

```python
timestamp: int | None = None
```

##### `lboxdlib.models.CommentCollection.to_dict`

```python
to_dict()
```

#### `lboxdlib.models.CreateListRequest`

```python
CreateListRequest(name, entries, published=False, sharePolicy='You', ranked=False, description='', tags=list())
```

**Functions:**

- [**from_dict**](#lboxdlib.models.CreateListRequest.from_dict) – 
- [**to_dict**](#lboxdlib.models.CreateListRequest.to_dict) – 

**Attributes:**

- [**description**](#lboxdlib.models.CreateListRequest.description) (<code>[str](#str)</code>) – 
- [**entries**](#lboxdlib.models.CreateListRequest.entries) (<code>[List](#typing.List)[[ListCommand](#lboxdlib.models.typedefs.ListCommand)]</code>) – 
- [**name**](#lboxdlib.models.CreateListRequest.name) (<code>[str](#str)</code>) – 
- [**published**](#lboxdlib.models.CreateListRequest.published) (<code>[bool](#bool)</code>) – 
- [**ranked**](#lboxdlib.models.CreateListRequest.ranked) (<code>[bool](#bool)</code>) – 
- [**sharePolicy**](#lboxdlib.models.CreateListRequest.sharePolicy) (<code>[SharePolicy](#lboxdlib.models.typedefs.SharePolicy)</code>) – 
- [**tags**](#lboxdlib.models.CreateListRequest.tags) (<code>[List](#typing.List)[[str](#str)]</code>) – 

##### `lboxdlib.models.CreateListRequest.description`

```python
description: str = ''
```

##### `lboxdlib.models.CreateListRequest.entries`

```python
entries: List[ListCommand]
```

##### `lboxdlib.models.CreateListRequest.from_dict`

```python
from_dict(data)
```

##### `lboxdlib.models.CreateListRequest.name`

```python
name: str
```

##### `lboxdlib.models.CreateListRequest.published`

```python
published: bool = False
```

##### `lboxdlib.models.CreateListRequest.ranked`

```python
ranked: bool = False
```

##### `lboxdlib.models.CreateListRequest.sharePolicy`

```python
sharePolicy: SharePolicy = 'You'
```

##### `lboxdlib.models.CreateListRequest.tags`

```python
tags: List[str] = field(default_factory=list)
```

##### `lboxdlib.models.CreateListRequest.to_dict`

```python
to_dict()
```

#### `lboxdlib.models.DiaryEntry`

```python
DiaryEntry(viewing_id, owner, film_slug, film_lid=None, film_uid=None, rating=None, review=None, viewing_date=None, tags=None, watched=None, in_watchlist=None, film_name=None, film_year=None, viewing_uid=None, review_lid=None, url=None, review_url=None, rewatch=None, liked_film=None)
```

One diary viewing, with ratings on the original integer 1–10 scale.

``review_url`` links to written review content; a diary listing does not
supply that content in ``review``. Missing ratings are ``None``.

**Functions:**

- [**from_dict**](#lboxdlib.models.DiaryEntry.from_dict) – 
- [**to_dict**](#lboxdlib.models.DiaryEntry.to_dict) – 

**Attributes:**

- [**film_lid**](#lboxdlib.models.DiaryEntry.film_lid) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**film_name**](#lboxdlib.models.DiaryEntry.film_name) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**film_slug**](#lboxdlib.models.DiaryEntry.film_slug) (<code>[str](#str)</code>) – 
- [**film_uid**](#lboxdlib.models.DiaryEntry.film_uid) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**film_year**](#lboxdlib.models.DiaryEntry.film_year) (<code>[Optional](#typing.Optional)[[int](#int)]</code>) – 
- [**in_watchlist**](#lboxdlib.models.DiaryEntry.in_watchlist) (<code>[Optional](#typing.Optional)[[bool](#bool)]</code>) – 
- [**liked_film**](#lboxdlib.models.DiaryEntry.liked_film) (<code>[Optional](#typing.Optional)[[bool](#bool)]</code>) – 
- [**owner**](#lboxdlib.models.DiaryEntry.owner) (<code>[str](#str)</code>) – 
- [**rating**](#lboxdlib.models.DiaryEntry.rating) (<code>[Optional](#typing.Optional)[[int](#int)]</code>) – 
- [**rating_stars**](#lboxdlib.models.DiaryEntry.rating_stars) (<code>[Optional](#typing.Optional)[[float](#float)]</code>) – Return the rating on the 0.5–5 star scale, or None when unrated.
- [**review**](#lboxdlib.models.DiaryEntry.review) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**review_lid**](#lboxdlib.models.DiaryEntry.review_lid) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**review_url**](#lboxdlib.models.DiaryEntry.review_url) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**rewatch**](#lboxdlib.models.DiaryEntry.rewatch) (<code>[Optional](#typing.Optional)[[bool](#bool)]</code>) – 
- [**tags**](#lboxdlib.models.DiaryEntry.tags) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**url**](#lboxdlib.models.DiaryEntry.url) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**viewing_date**](#lboxdlib.models.DiaryEntry.viewing_date) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**viewing_id**](#lboxdlib.models.DiaryEntry.viewing_id) (<code>[int](#int)</code>) – 
- [**viewing_uid**](#lboxdlib.models.DiaryEntry.viewing_uid) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**watched**](#lboxdlib.models.DiaryEntry.watched) (<code>[Optional](#typing.Optional)[[bool](#bool)]</code>) – 

##### `lboxdlib.models.DiaryEntry.film_lid`

```python
film_lid: Optional[str] = None
```

##### `lboxdlib.models.DiaryEntry.film_name`

```python
film_name: Optional[str] = None
```

##### `lboxdlib.models.DiaryEntry.film_slug`

```python
film_slug: str
```

##### `lboxdlib.models.DiaryEntry.film_uid`

```python
film_uid: Optional[str] = None
```

##### `lboxdlib.models.DiaryEntry.film_year`

```python
film_year: Optional[int] = None
```

##### `lboxdlib.models.DiaryEntry.from_dict`

```python
from_dict(data)
```

##### `lboxdlib.models.DiaryEntry.in_watchlist`

```python
in_watchlist: Optional[bool] = None
```

##### `lboxdlib.models.DiaryEntry.liked_film`

```python
liked_film: Optional[bool] = None
```

##### `lboxdlib.models.DiaryEntry.owner`

```python
owner: str
```

##### `lboxdlib.models.DiaryEntry.rating`

```python
rating: Optional[int] = None
```

##### `lboxdlib.models.DiaryEntry.rating_stars`

```python
rating_stars: Optional[float]
```

Return the rating on the 0.5–5 star scale, or None when unrated.

##### `lboxdlib.models.DiaryEntry.review`

```python
review: Optional[str] = None
```

##### `lboxdlib.models.DiaryEntry.review_lid`

```python
review_lid: Optional[str] = None
```

##### `lboxdlib.models.DiaryEntry.review_url`

```python
review_url: Optional[str] = None
```

##### `lboxdlib.models.DiaryEntry.rewatch`

```python
rewatch: Optional[bool] = None
```

##### `lboxdlib.models.DiaryEntry.tags`

```python
tags: Optional[str] = None
```

##### `lboxdlib.models.DiaryEntry.to_dict`

```python
to_dict()
```

##### `lboxdlib.models.DiaryEntry.url`

```python
url: Optional[str] = None
```

##### `lboxdlib.models.DiaryEntry.viewing_date`

```python
viewing_date: Optional[str] = None
```

##### `lboxdlib.models.DiaryEntry.viewing_id`

```python
viewing_id: int
```

##### `lboxdlib.models.DiaryEntry.viewing_uid`

```python
viewing_uid: Optional[str] = None
```

##### `lboxdlib.models.DiaryEntry.watched`

```python
watched: Optional[bool] = None
```

#### `lboxdlib.models.FilmSummary`

```python
FilmSummary(lid, name, uid=None, link=None, releaseYear=None, runTime=None, rating=None, poster=None, directors=list(), genres=list(), links=list(), omdb_plot=None, omdb=None, tmdb=None)
```

**Functions:**

- [**from_dict**](#lboxdlib.models.FilmSummary.from_dict) – 
- [**from_soup**](#lboxdlib.models.FilmSummary.from_soup) – 
- [**is_director**](#lboxdlib.models.FilmSummary.is_director) – 
- [**is_genre**](#lboxdlib.models.FilmSummary.is_genre) – 
- [**to_dict**](#lboxdlib.models.FilmSummary.to_dict) – 

**Attributes:**

- [**directors**](#lboxdlib.models.FilmSummary.directors) (<code>[List](#typing.List)[[PersonSummary](#lboxdlib.models.typedefs.PersonSummary)]</code>) – 
- [**display_title**](#lboxdlib.models.FilmSummary.display_title) (<code>[str](#str)</code>) – 
- [**filmId**](#lboxdlib.models.FilmSummary.filmId) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**film_id**](#lboxdlib.models.FilmSummary.film_id) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**film_uid_url**](#lboxdlib.models.FilmSummary.film_uid_url) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**genres**](#lboxdlib.models.FilmSummary.genres) (<code>[List](#typing.List)[[Genre](#lboxdlib.models.typedefs.Genre)]</code>) – 
- [**imdb_id**](#lboxdlib.models.FilmSummary.imdb_id) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**lid**](#lboxdlib.models.FilmSummary.lid) (<code>[str](#str)</code>) – 
- [**link**](#lboxdlib.models.FilmSummary.link) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**links**](#lboxdlib.models.FilmSummary.links) (<code>[List](#typing.List)[[Link](#lboxdlib.models.typedefs.Link)]</code>) – 
- [**name**](#lboxdlib.models.FilmSummary.name) (<code>[str](#str)</code>) – 
- [**omdb**](#lboxdlib.models.FilmSummary.omdb) (<code>[Optional](#typing.Optional)[[Dict](#typing.Dict)[[str](#str), [Any](#typing.Any)]]</code>) – 
- [**omdb_plot**](#lboxdlib.models.FilmSummary.omdb_plot) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**poster**](#lboxdlib.models.FilmSummary.poster) (<code>[Optional](#typing.Optional)[[ImageSet](#lboxdlib.models.typedefs.ImageSet)]</code>) – 
- [**rating**](#lboxdlib.models.FilmSummary.rating) (<code>[Optional](#typing.Optional)[[float](#float)]</code>) – 
- [**releaseYear**](#lboxdlib.models.FilmSummary.releaseYear) (<code>[Optional](#typing.Optional)[[int](#int)]</code>) – 
- [**runTime**](#lboxdlib.models.FilmSummary.runTime) (<code>[Optional](#typing.Optional)[[int](#int)]</code>) – 
- [**runtime**](#lboxdlib.models.FilmSummary.runtime) (<code>[Optional](#typing.Optional)[[int](#int)]</code>) – 
- [**slug**](#lboxdlib.models.FilmSummary.slug) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**title**](#lboxdlib.models.FilmSummary.title) (<code>[str](#str)</code>) – 
- [**tmdb**](#lboxdlib.models.FilmSummary.tmdb) (<code>[Optional](#typing.Optional)[[Dict](#typing.Dict)[[str](#str), [Any](#typing.Any)]]</code>) – 
- [**tmdb_id**](#lboxdlib.models.FilmSummary.tmdb_id) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**uid**](#lboxdlib.models.FilmSummary.uid) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**url**](#lboxdlib.models.FilmSummary.url) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**year**](#lboxdlib.models.FilmSummary.year) (<code>[Optional](#typing.Optional)[[int](#int)]</code>) – 

##### `lboxdlib.models.FilmSummary.directors`

```python
directors: List[PersonSummary] = field(default_factory=list)
```

##### `lboxdlib.models.FilmSummary.display_title`

```python
display_title: str
```

##### `lboxdlib.models.FilmSummary.filmId`

```python
filmId: Optional[str]
```

##### `lboxdlib.models.FilmSummary.film_id`

```python
film_id: Optional[str]
```

##### `lboxdlib.models.FilmSummary.film_uid_url`

```python
film_uid_url: Optional[str]
```

##### `lboxdlib.models.FilmSummary.from_dict`

```python
from_dict(data)
```

##### `lboxdlib.models.FilmSummary.from_soup`

```python
from_soup(tag)
```

##### `lboxdlib.models.FilmSummary.genres`

```python
genres: List[Genre] = field(default_factory=list)
```

##### `lboxdlib.models.FilmSummary.imdb_id`

```python
imdb_id: Optional[str]
```

##### `lboxdlib.models.FilmSummary.is_director`

```python
is_director(director)
```

##### `lboxdlib.models.FilmSummary.is_genre`

```python
is_genre(gen)
```

##### `lboxdlib.models.FilmSummary.lid`

```python
lid: str
```

##### `lboxdlib.models.FilmSummary.link`

```python
link: Optional[str] = None
```

##### `lboxdlib.models.FilmSummary.links`

```python
links: List[Link] = field(default_factory=list)
```

##### `lboxdlib.models.FilmSummary.name`

```python
name: str
```

##### `lboxdlib.models.FilmSummary.omdb`

```python
omdb: Optional[Dict[str, Any]] = None
```

##### `lboxdlib.models.FilmSummary.omdb_plot`

```python
omdb_plot: Optional[str] = None
```

##### `lboxdlib.models.FilmSummary.poster`

```python
poster: Optional[ImageSet] = None
```

##### `lboxdlib.models.FilmSummary.rating`

```python
rating: Optional[float] = None
```

##### `lboxdlib.models.FilmSummary.releaseYear`

```python
releaseYear: Optional[int] = None
```

##### `lboxdlib.models.FilmSummary.runTime`

```python
runTime: Optional[int] = None
```

##### `lboxdlib.models.FilmSummary.runtime`

```python
runtime: Optional[int]
```

##### `lboxdlib.models.FilmSummary.slug`

```python
slug: Optional[str]
```

##### `lboxdlib.models.FilmSummary.title`

```python
title: str
```

##### `lboxdlib.models.FilmSummary.tmdb`

```python
tmdb: Optional[Dict[str, Any]] = None
```

##### `lboxdlib.models.FilmSummary.tmdb_id`

```python
tmdb_id: Optional[str]
```

##### `lboxdlib.models.FilmSummary.to_dict`

```python
to_dict()
```

##### `lboxdlib.models.FilmSummary.uid`

```python
uid: Optional[str] = None
```

##### `lboxdlib.models.FilmSummary.url`

```python
url: Optional[str]
```

##### `lboxdlib.models.FilmSummary.year`

```python
year: Optional[int]
```

#### `lboxdlib.models.Genre`

```python
Genre(lid, name)
```

**Functions:**

- [**from_dict**](#lboxdlib.models.Genre.from_dict) – 
- [**to_dict**](#lboxdlib.models.Genre.to_dict) – 

**Attributes:**

- [**lid**](#lboxdlib.models.Genre.lid) (<code>[str](#str)</code>) – 
- [**name**](#lboxdlib.models.Genre.name) (<code>[str](#str)</code>) – 

##### `lboxdlib.models.Genre.from_dict`

```python
from_dict(data)
```

##### `lboxdlib.models.Genre.lid`

```python
lid: str
```

##### `lboxdlib.models.Genre.name`

```python
name: str
```

##### `lboxdlib.models.Genre.to_dict`

```python
to_dict()
```

#### `lboxdlib.models.ImageSet`

```python
ImageSet(sizes=list())
```

**Functions:**

- [**from_dict**](#lboxdlib.models.ImageSet.from_dict) – 
- [**to_dict**](#lboxdlib.models.ImageSet.to_dict) – 

**Attributes:**

- [**sizes**](#lboxdlib.models.ImageSet.sizes) (<code>[List](#typing.List)[[ImageSize](#lboxdlib.models.typedefs.ImageSize)]</code>) – 

##### `lboxdlib.models.ImageSet.from_dict`

```python
from_dict(data)
```

##### `lboxdlib.models.ImageSet.sizes`

```python
sizes: List[ImageSize] = field(default_factory=list)
```

##### `lboxdlib.models.ImageSet.to_dict`

```python
to_dict()
```

#### `lboxdlib.models.ImageSize`

```python
ImageSize(width, height, url)
```

**Functions:**

- [**from_dict**](#lboxdlib.models.ImageSize.from_dict) – 
- [**to_dict**](#lboxdlib.models.ImageSize.to_dict) – 

**Attributes:**

- [**height**](#lboxdlib.models.ImageSize.height) (<code>[int](#int)</code>) – 
- [**url**](#lboxdlib.models.ImageSize.url) (<code>[str](#str)</code>) – 
- [**width**](#lboxdlib.models.ImageSize.width) (<code>[int](#int)</code>) – 

##### `lboxdlib.models.ImageSize.from_dict`

```python
from_dict(data)
```

##### `lboxdlib.models.ImageSize.height`

```python
height: int
```

##### `lboxdlib.models.ImageSize.to_dict`

```python
to_dict()
```

##### `lboxdlib.models.ImageSize.url`

```python
url: str
```

##### `lboxdlib.models.ImageSize.width`

```python
width: int
```

#### `lboxdlib.models.Link`

```python
Link(type, id, url)
```

**Functions:**

- [**from_dict**](#lboxdlib.models.Link.from_dict) – 
- [**to_dict**](#lboxdlib.models.Link.to_dict) – 

**Attributes:**

- [**id**](#lboxdlib.models.Link.id) (<code>[str](#str)</code>) – 
- [**type**](#lboxdlib.models.Link.type) (<code>[str](#str)</code>) – 
- [**url**](#lboxdlib.models.Link.url) (<code>[str](#str)</code>) – 

##### `lboxdlib.models.Link.from_dict`

```python
from_dict(data)
```

##### `lboxdlib.models.Link.id`

```python
id: str
```

##### `lboxdlib.models.Link.to_dict`

```python
to_dict()
```

##### `lboxdlib.models.Link.type`

```python
type: str
```

##### `lboxdlib.models.Link.url`

```python
url: str
```

#### `lboxdlib.models.ListAction`

```python
ListAction = Literal['ADD', 'DELETE', 'UPDATE']
```

#### `lboxdlib.models.ListCommand`

```python
ListCommand(action, film=None, position=None, newPosition=None)
```

**Functions:**

- [**from_dict**](#lboxdlib.models.ListCommand.from_dict) – 
- [**to_dict**](#lboxdlib.models.ListCommand.to_dict) – 

**Attributes:**

- [**action**](#lboxdlib.models.ListCommand.action) (<code>[ListAction](#lboxdlib.models.typedefs.ListAction)</code>) – 
- [**film**](#lboxdlib.models.ListCommand.film) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**newPosition**](#lboxdlib.models.ListCommand.newPosition) (<code>[Optional](#typing.Optional)[[int](#int)]</code>) – 
- [**position**](#lboxdlib.models.ListCommand.position) (<code>[Optional](#typing.Optional)[[int](#int)]</code>) – 

##### `lboxdlib.models.ListCommand.action`

```python
action: ListAction
```

##### `lboxdlib.models.ListCommand.film`

```python
film: Optional[str] = None
```

##### `lboxdlib.models.ListCommand.from_dict`

```python
from_dict(data)
```

##### `lboxdlib.models.ListCommand.newPosition`

```python
newPosition: Optional[int] = None
```

##### `lboxdlib.models.ListCommand.position`

```python
position: Optional[int] = None
```

##### `lboxdlib.models.ListCommand.to_dict`

```python
to_dict()
```

#### `lboxdlib.models.ListPreviewEntry`

```python
ListPreviewEntry(film)
```

**Functions:**

- [**from_dict**](#lboxdlib.models.ListPreviewEntry.from_dict) – 
- [**to_dict**](#lboxdlib.models.ListPreviewEntry.to_dict) – 

**Attributes:**

- [**film**](#lboxdlib.models.ListPreviewEntry.film) (<code>[FilmSummary](#lboxdlib.models.typedefs.FilmSummary)</code>) – 

##### `lboxdlib.models.ListPreviewEntry.film`

```python
film: FilmSummary
```

##### `lboxdlib.models.ListPreviewEntry.from_dict`

```python
from_dict(data)
```

##### `lboxdlib.models.ListPreviewEntry.to_dict`

```python
to_dict()
```

#### `lboxdlib.models.ListRecord`

```python
ListRecord(lid, name, filmCount, published, ranked, descriptionLbml=None, description=None, tags=list(), whenCreated=None, whenUpdated=None, sharePolicy=None, previewEntries=list(), links=list())
```

**Functions:**

- [**from_dict**](#lboxdlib.models.ListRecord.from_dict) – 
- [**to_dict**](#lboxdlib.models.ListRecord.to_dict) – 

**Attributes:**

- [**description**](#lboxdlib.models.ListRecord.description) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**descriptionLbml**](#lboxdlib.models.ListRecord.descriptionLbml) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**filmCount**](#lboxdlib.models.ListRecord.filmCount) (<code>[int](#int)</code>) – 
- [**lid**](#lboxdlib.models.ListRecord.lid) (<code>[str](#str)</code>) – 
- [**links**](#lboxdlib.models.ListRecord.links) (<code>[List](#typing.List)[[Link](#lboxdlib.models.typedefs.Link)]</code>) – 
- [**name**](#lboxdlib.models.ListRecord.name) (<code>[str](#str)</code>) – 
- [**previewEntries**](#lboxdlib.models.ListRecord.previewEntries) (<code>[List](#typing.List)[[ListPreviewEntry](#lboxdlib.models.typedefs.ListPreviewEntry)]</code>) – 
- [**published**](#lboxdlib.models.ListRecord.published) (<code>[bool](#bool)</code>) – 
- [**ranked**](#lboxdlib.models.ListRecord.ranked) (<code>[bool](#bool)</code>) – 
- [**sharePolicy**](#lboxdlib.models.ListRecord.sharePolicy) (<code>[Optional](#typing.Optional)[[SharePolicy](#lboxdlib.models.typedefs.SharePolicy)]</code>) – 
- [**tags**](#lboxdlib.models.ListRecord.tags) (<code>[List](#typing.List)[[str](#str)]</code>) – 
- [**url**](#lboxdlib.models.ListRecord.url) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**whenCreated**](#lboxdlib.models.ListRecord.whenCreated) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**whenUpdated**](#lboxdlib.models.ListRecord.whenUpdated) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 

##### `lboxdlib.models.ListRecord.description`

```python
description: Optional[str] = None
```

##### `lboxdlib.models.ListRecord.descriptionLbml`

```python
descriptionLbml: Optional[str] = None
```

##### `lboxdlib.models.ListRecord.filmCount`

```python
filmCount: int
```

##### `lboxdlib.models.ListRecord.from_dict`

```python
from_dict(data)
```

##### `lboxdlib.models.ListRecord.lid`

```python
lid: str
```

##### `lboxdlib.models.ListRecord.links`

```python
links: List[Link] = field(default_factory=list)
```

##### `lboxdlib.models.ListRecord.name`

```python
name: str
```

##### `lboxdlib.models.ListRecord.previewEntries`

```python
previewEntries: List[ListPreviewEntry] = field(default_factory=list)
```

##### `lboxdlib.models.ListRecord.published`

```python
published: bool
```

##### `lboxdlib.models.ListRecord.ranked`

```python
ranked: bool
```

##### `lboxdlib.models.ListRecord.sharePolicy`

```python
sharePolicy: Optional[SharePolicy] = None
```

##### `lboxdlib.models.ListRecord.tags`

```python
tags: List[str] = field(default_factory=list)
```

##### `lboxdlib.models.ListRecord.to_dict`

```python
to_dict()
```

##### `lboxdlib.models.ListRecord.url`

```python
url: Optional[str]
```

##### `lboxdlib.models.ListRecord.whenCreated`

```python
whenCreated: Optional[str] = None
```

##### `lboxdlib.models.ListRecord.whenUpdated`

```python
whenUpdated: Optional[str] = None
```

#### `lboxdlib.models.ListResponse`

```python
ListResponse(data, messages=list())
```

**Functions:**

- [**from_dict**](#lboxdlib.models.ListResponse.from_dict) – 
- [**to_dict**](#lboxdlib.models.ListResponse.to_dict) – 

**Attributes:**

- [**data**](#lboxdlib.models.ListResponse.data) (<code>[ListRecord](#lboxdlib.models.typedefs.ListRecord)</code>) – 
- [**messages**](#lboxdlib.models.ListResponse.messages) (<code>[List](#typing.List)[[Any](#typing.Any)]</code>) – 

##### `lboxdlib.models.ListResponse.data`

```python
data: ListRecord
```

##### `lboxdlib.models.ListResponse.from_dict`

```python
from_dict(payload)
```

##### `lboxdlib.models.ListResponse.messages`

```python
messages: List[Any] = field(default_factory=list)
```

##### `lboxdlib.models.ListResponse.to_dict`

```python
to_dict()
```

#### `lboxdlib.models.MemberPosters`

Bases: <code>[Enum](#enum.Enum)</code>

**Attributes:**

- [**ANY**](#lboxdlib.models.MemberPosters.ANY) – 
- [**NO**](#lboxdlib.models.MemberPosters.NO) – 
- [**THEIR**](#lboxdlib.models.MemberPosters.THEIR) – 
- [**YOUR**](#lboxdlib.models.MemberPosters.YOUR) – 

##### `lboxdlib.models.MemberPosters.ANY`

```python
ANY = 'Any'
```

##### `lboxdlib.models.MemberPosters.NO`

```python
NO = 'No'
```

##### `lboxdlib.models.MemberPosters.THEIR`

```python
THEIR = 'Only their'
```

##### `lboxdlib.models.MemberPosters.YOUR`

```python
YOUR = 'Only your'
```

#### `lboxdlib.models.MemberPronoun`

Bases: <code>[Enum](#enum.Enum)</code>

**Attributes:**

- [**HE_HIS**](#lboxdlib.models.MemberPronoun.HE_HIS) – 
- [**HE_THEIR**](#lboxdlib.models.MemberPronoun.HE_THEIR) – 
- [**IT_ITS**](#lboxdlib.models.MemberPronoun.IT_ITS) – 
- [**SHE_HER**](#lboxdlib.models.MemberPronoun.SHE_HER) – 
- [**SHE_THEIR**](#lboxdlib.models.MemberPronoun.SHE_THEIR) – 
- [**THEY_THEIR**](#lboxdlib.models.MemberPronoun.THEY_THEIR) – 
- [**XE_XYR**](#lboxdlib.models.MemberPronoun.XE_XYR) – 
- [**ZE_HIR**](#lboxdlib.models.MemberPronoun.ZE_HIR) – 
- [**ZE_ZIR**](#lboxdlib.models.MemberPronoun.ZE_ZIR) – 

##### `lboxdlib.models.MemberPronoun.HE_HIS`

```python
HE_HIS = 'he/his'
```

##### `lboxdlib.models.MemberPronoun.HE_THEIR`

```python
HE_THEIR = 'he/their'
```

##### `lboxdlib.models.MemberPronoun.IT_ITS`

```python
IT_ITS = 'it/its'
```

##### `lboxdlib.models.MemberPronoun.SHE_HER`

```python
SHE_HER = 'she/her'
```

##### `lboxdlib.models.MemberPronoun.SHE_THEIR`

```python
SHE_THEIR = 'she/their'
```

##### `lboxdlib.models.MemberPronoun.THEY_THEIR`

```python
THEY_THEIR = 'they/their'
```

##### `lboxdlib.models.MemberPronoun.XE_XYR`

```python
XE_XYR = 'xe/xyr'
```

##### `lboxdlib.models.MemberPronoun.ZE_HIR`

```python
ZE_HIR = 'ze/hir'
```

##### `lboxdlib.models.MemberPronoun.ZE_ZIR`

```python
ZE_ZIR = 'ze/zir'
```

#### `lboxdlib.models.MemberSummary`

```python
MemberSummary(username, givenName, familyName, slug, location, website, bio, pronoun=MemberPronoun.THEY_THEIR, posters=MemberPosters.NO, includeInMembers=True, adultContent=False, avatarUrl=None)
```

**Functions:**

- [**from_dict**](#lboxdlib.models.MemberSummary.from_dict) – 
- [**to_dict**](#lboxdlib.models.MemberSummary.to_dict) – 

**Attributes:**

- [**adultContent**](#lboxdlib.models.MemberSummary.adultContent) (<code>[bool](#bool)</code>) – 
- [**avatarUrl**](#lboxdlib.models.MemberSummary.avatarUrl) (<code>[str](#str) | None</code>) – 
- [**bio**](#lboxdlib.models.MemberSummary.bio) (<code>[str](#str) | None</code>) – 
- [**displayName**](#lboxdlib.models.MemberSummary.displayName) (<code>[str](#str)</code>) – 
- [**familyName**](#lboxdlib.models.MemberSummary.familyName) (<code>[str](#str) | None</code>) – 
- [**givenName**](#lboxdlib.models.MemberSummary.givenName) (<code>[str](#str) | None</code>) – 
- [**includeInMembers**](#lboxdlib.models.MemberSummary.includeInMembers) (<code>[bool](#bool)</code>) – 
- [**location**](#lboxdlib.models.MemberSummary.location) (<code>[str](#str)</code>) – 
- [**name**](#lboxdlib.models.MemberSummary.name) (<code>[str](#str)</code>) – 
- [**posters**](#lboxdlib.models.MemberSummary.posters) (<code>[MemberPosters](#lboxdlib.models.typedefs.MemberPosters)</code>) – 
- [**pronoun**](#lboxdlib.models.MemberSummary.pronoun) (<code>[MemberPronoun](#lboxdlib.models.typedefs.MemberPronoun)</code>) – 
- [**slug**](#lboxdlib.models.MemberSummary.slug) (<code>[str](#str)</code>) – 
- [**url**](#lboxdlib.models.MemberSummary.url) (<code>[str](#str)</code>) – 
- [**username**](#lboxdlib.models.MemberSummary.username) (<code>[str](#str)</code>) – 
- [**website**](#lboxdlib.models.MemberSummary.website) (<code>[str](#str) | None</code>) – 

##### `lboxdlib.models.MemberSummary.adultContent`

```python
adultContent: bool = False
```

##### `lboxdlib.models.MemberSummary.avatarUrl`

```python
avatarUrl: str | None = None
```

##### `lboxdlib.models.MemberSummary.bio`

```python
bio: str | None
```

##### `lboxdlib.models.MemberSummary.displayName`

```python
displayName: str
```

##### `lboxdlib.models.MemberSummary.familyName`

```python
familyName: str | None
```

##### `lboxdlib.models.MemberSummary.from_dict`

```python
from_dict(data)
```

##### `lboxdlib.models.MemberSummary.givenName`

```python
givenName: str | None
```

##### `lboxdlib.models.MemberSummary.includeInMembers`

```python
includeInMembers: bool = True
```

##### `lboxdlib.models.MemberSummary.location`

```python
location: str
```

##### `lboxdlib.models.MemberSummary.name`

```python
name: str
```

##### `lboxdlib.models.MemberSummary.posters`

```python
posters: MemberPosters = MemberPosters.NO
```

##### `lboxdlib.models.MemberSummary.pronoun`

```python
pronoun: MemberPronoun = MemberPronoun.THEY_THEIR
```

##### `lboxdlib.models.MemberSummary.slug`

```python
slug: str
```

##### `lboxdlib.models.MemberSummary.to_dict`

```python
to_dict()
```

##### `lboxdlib.models.MemberSummary.url`

```python
url: str
```

##### `lboxdlib.models.MemberSummary.username`

```python
username: str
```

##### `lboxdlib.models.MemberSummary.website`

```python
website: str | None
```

#### `lboxdlib.models.PersonSummary`

```python
PersonSummary(lid, name, tmdbid=None, poster=None)
```

**Functions:**

- [**from_dict**](#lboxdlib.models.PersonSummary.from_dict) – 
- [**to_dict**](#lboxdlib.models.PersonSummary.to_dict) – 

**Attributes:**

- [**lid**](#lboxdlib.models.PersonSummary.lid) (<code>[str](#str)</code>) – 
- [**name**](#lboxdlib.models.PersonSummary.name) (<code>[str](#str)</code>) – 
- [**poster**](#lboxdlib.models.PersonSummary.poster) (<code>[Optional](#typing.Optional)[[ImageSet](#lboxdlib.models.typedefs.ImageSet)]</code>) – 
- [**tmdbid**](#lboxdlib.models.PersonSummary.tmdbid) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 

##### `lboxdlib.models.PersonSummary.from_dict`

```python
from_dict(data)
```

##### `lboxdlib.models.PersonSummary.lid`

```python
lid: str
```

##### `lboxdlib.models.PersonSummary.name`

```python
name: str
```

##### `lboxdlib.models.PersonSummary.poster`

```python
poster: Optional[ImageSet] = None
```

##### `lboxdlib.models.PersonSummary.tmdbid`

```python
tmdbid: Optional[str] = None
```

##### `lboxdlib.models.PersonSummary.to_dict`

```python
to_dict()
```

#### `lboxdlib.models.ReviewSummary`

```python
ReviewSummary(owner, ownerDisplayName, filmSlug, filmName, filmYear=None, filmLid=None, filmUid=None, viewingUid=None, viewingId=None, reviewLid=None, reviewUrl=None, reviewsUrl=None, reviewCountForFilm=None, isNumberedReview=False, date=None, viewingAction=None, rating=None, ratingText=None, likedFilm=False, reviewText=None, reviewHtml=None, fullTextUrl=None, likesCount=None, likesUrl=None, commentsCount=None, commentsUrl=None, tags=list(), tagDetails=list(), isFullReview=False)
```

**Functions:**

- [**from_dict**](#lboxdlib.models.ReviewSummary.from_dict) – 
- [**to_dict**](#lboxdlib.models.ReviewSummary.to_dict) – 

**Attributes:**

- [**commentsCount**](#lboxdlib.models.ReviewSummary.commentsCount) (<code>[int](#int) | None</code>) – 
- [**commentsUrl**](#lboxdlib.models.ReviewSummary.commentsUrl) (<code>[str](#str) | None</code>) – 
- [**date**](#lboxdlib.models.ReviewSummary.date) (<code>[str](#str) | None</code>) – 
- [**filmLid**](#lboxdlib.models.ReviewSummary.filmLid) (<code>[str](#str) | None</code>) – 
- [**filmName**](#lboxdlib.models.ReviewSummary.filmName) (<code>[str](#str) | None</code>) – 
- [**filmSlug**](#lboxdlib.models.ReviewSummary.filmSlug) (<code>[str](#str) | None</code>) – 
- [**filmUid**](#lboxdlib.models.ReviewSummary.filmUid) (<code>[str](#str) | None</code>) – 
- [**filmYear**](#lboxdlib.models.ReviewSummary.filmYear) (<code>[int](#int) | None</code>) – 
- [**fullTextUrl**](#lboxdlib.models.ReviewSummary.fullTextUrl) (<code>[str](#str) | None</code>) – 
- [**isFullReview**](#lboxdlib.models.ReviewSummary.isFullReview) (<code>[bool](#bool)</code>) – 
- [**isNumberedReview**](#lboxdlib.models.ReviewSummary.isNumberedReview) (<code>[bool](#bool)</code>) – 
- [**likedFilm**](#lboxdlib.models.ReviewSummary.likedFilm) (<code>[bool](#bool)</code>) – 
- [**likesCount**](#lboxdlib.models.ReviewSummary.likesCount) (<code>[int](#int) | None</code>) – 
- [**likesUrl**](#lboxdlib.models.ReviewSummary.likesUrl) (<code>[str](#str) | None</code>) – 
- [**owner**](#lboxdlib.models.ReviewSummary.owner) (<code>[str](#str) | None</code>) – 
- [**ownerDisplayName**](#lboxdlib.models.ReviewSummary.ownerDisplayName) (<code>[str](#str) | None</code>) – 
- [**rating**](#lboxdlib.models.ReviewSummary.rating) (<code>[float](#float) | None</code>) – 
- [**ratingText**](#lboxdlib.models.ReviewSummary.ratingText) (<code>[str](#str) | None</code>) – 
- [**reviewCountForFilm**](#lboxdlib.models.ReviewSummary.reviewCountForFilm) (<code>[int](#int) | None</code>) – 
- [**reviewHtml**](#lboxdlib.models.ReviewSummary.reviewHtml) (<code>[str](#str) | None</code>) – 
- [**reviewLid**](#lboxdlib.models.ReviewSummary.reviewLid) (<code>[str](#str) | None</code>) – 
- [**reviewText**](#lboxdlib.models.ReviewSummary.reviewText) (<code>[str](#str) | None</code>) – 
- [**reviewUrl**](#lboxdlib.models.ReviewSummary.reviewUrl) (<code>[str](#str) | None</code>) – 
- [**reviewsUrl**](#lboxdlib.models.ReviewSummary.reviewsUrl) (<code>[str](#str) | None</code>) – 
- [**tagDetails**](#lboxdlib.models.ReviewSummary.tagDetails) (<code>[list](#list)[[TagSummary](#lboxdlib.models.tags.TagSummary)]</code>) – 
- [**tags**](#lboxdlib.models.ReviewSummary.tags) (<code>[list](#list)[[str](#str)]</code>) – 
- [**viewingAction**](#lboxdlib.models.ReviewSummary.viewingAction) (<code>[str](#str) | None</code>) – 
- [**viewingId**](#lboxdlib.models.ReviewSummary.viewingId) (<code>[int](#int) | None</code>) – 
- [**viewingUid**](#lboxdlib.models.ReviewSummary.viewingUid) (<code>[str](#str) | None</code>) – 

##### `lboxdlib.models.ReviewSummary.commentsCount`

```python
commentsCount: int | None = None
```

##### `lboxdlib.models.ReviewSummary.commentsUrl`

```python
commentsUrl: str | None = None
```

##### `lboxdlib.models.ReviewSummary.date`

```python
date: str | None = None
```

##### `lboxdlib.models.ReviewSummary.filmLid`

```python
filmLid: str | None = None
```

##### `lboxdlib.models.ReviewSummary.filmName`

```python
filmName: str | None
```

##### `lboxdlib.models.ReviewSummary.filmSlug`

```python
filmSlug: str | None
```

##### `lboxdlib.models.ReviewSummary.filmUid`

```python
filmUid: str | None = None
```

##### `lboxdlib.models.ReviewSummary.filmYear`

```python
filmYear: int | None = None
```

##### `lboxdlib.models.ReviewSummary.from_dict`

```python
from_dict(data)
```

##### `lboxdlib.models.ReviewSummary.fullTextUrl`

```python
fullTextUrl: str | None = None
```

##### `lboxdlib.models.ReviewSummary.isFullReview`

```python
isFullReview: bool = False
```

##### `lboxdlib.models.ReviewSummary.isNumberedReview`

```python
isNumberedReview: bool = False
```

##### `lboxdlib.models.ReviewSummary.likedFilm`

```python
likedFilm: bool = False
```

##### `lboxdlib.models.ReviewSummary.likesCount`

```python
likesCount: int | None = None
```

##### `lboxdlib.models.ReviewSummary.likesUrl`

```python
likesUrl: str | None = None
```

##### `lboxdlib.models.ReviewSummary.owner`

```python
owner: str | None
```

##### `lboxdlib.models.ReviewSummary.ownerDisplayName`

```python
ownerDisplayName: str | None
```

##### `lboxdlib.models.ReviewSummary.rating`

```python
rating: float | None = None
```

##### `lboxdlib.models.ReviewSummary.ratingText`

```python
ratingText: str | None = None
```

##### `lboxdlib.models.ReviewSummary.reviewCountForFilm`

```python
reviewCountForFilm: int | None = None
```

##### `lboxdlib.models.ReviewSummary.reviewHtml`

```python
reviewHtml: str | None = None
```

##### `lboxdlib.models.ReviewSummary.reviewLid`

```python
reviewLid: str | None = None
```

##### `lboxdlib.models.ReviewSummary.reviewText`

```python
reviewText: str | None = None
```

##### `lboxdlib.models.ReviewSummary.reviewUrl`

```python
reviewUrl: str | None = None
```

##### `lboxdlib.models.ReviewSummary.reviewsUrl`

```python
reviewsUrl: str | None = None
```

##### `lboxdlib.models.ReviewSummary.tagDetails`

```python
tagDetails: list[TagSummary] = field(default_factory=list)
```

##### `lboxdlib.models.ReviewSummary.tags`

```python
tags: list[str] = field(default_factory=list)
```

##### `lboxdlib.models.ReviewSummary.to_dict`

```python
to_dict()
```

##### `lboxdlib.models.ReviewSummary.viewingAction`

```python
viewingAction: str | None = None
```

##### `lboxdlib.models.ReviewSummary.viewingId`

```python
viewingId: int | None = None
```

##### `lboxdlib.models.ReviewSummary.viewingUid`

```python
viewingUid: str | None = None
```

#### `lboxdlib.models.SharePolicy`

```python
SharePolicy = Literal['You', 'Anyone', 'Friends']
```

#### `lboxdlib.models.TagSummary`

```python
TagSummary(name, slug, url, owner=None)
```

A Letterboxd tag link and its display label.

**Functions:**

- [**from_dict**](#lboxdlib.models.TagSummary.from_dict) – 
- [**to_dict**](#lboxdlib.models.TagSummary.to_dict) – 

**Attributes:**

- [**name**](#lboxdlib.models.TagSummary.name) (<code>[str](#str)</code>) – 
- [**owner**](#lboxdlib.models.TagSummary.owner) (<code>[str](#str) | None</code>) – 
- [**slug**](#lboxdlib.models.TagSummary.slug) (<code>[str](#str)</code>) – 
- [**url**](#lboxdlib.models.TagSummary.url) (<code>[str](#str)</code>) – 

##### `lboxdlib.models.TagSummary.from_dict`

```python
from_dict(data)
```

##### `lboxdlib.models.TagSummary.name`

```python
name: str
```

##### `lboxdlib.models.TagSummary.owner`

```python
owner: str | None = None
```

##### `lboxdlib.models.TagSummary.slug`

```python
slug: str
```

##### `lboxdlib.models.TagSummary.to_dict`

```python
to_dict()
```

##### `lboxdlib.models.TagSummary.url`

```python
url: str
```

#### `lboxdlib.models.comments`

Models for Letterboxd review comments and comment-list responses.

**Classes:**

- [**Comment**](#lboxdlib.models.comments.Comment) – A Letterboxd review-comment record parsed from comment-list HTML.
- [**CommentCollection**](#lboxdlib.models.comments.CommentCollection) – Collection metadata plus comment records from a snapshot or delta.

##### `lboxdlib.models.comments.Comment`

```python
Comment(commentId=None, username=None, displayName=None, avatarUrl=None, creationTimestamp=None, timestamp=None, createdAt=None, permalink=None, commentText=None, commentHtml=None, edited=False, deleted=False, deletedBy=None, editUrl=None, deleteUrl=None, undeleteUrl=None, fullTextUrl=None, editWindowExpiry=None)
```

A Letterboxd review-comment record parsed from comment-list HTML.

**Functions:**

- [**from_dict**](#lboxdlib.models.comments.Comment.from_dict) – 
- [**to_dict**](#lboxdlib.models.comments.Comment.to_dict) – 

**Attributes:**

- [**avatarUrl**](#lboxdlib.models.comments.Comment.avatarUrl) (<code>[str](#str) | None</code>) – 
- [**commentHtml**](#lboxdlib.models.comments.Comment.commentHtml) (<code>[str](#str) | None</code>) – 
- [**commentId**](#lboxdlib.models.comments.Comment.commentId) (<code>[int](#int) | None</code>) – 
- [**commentText**](#lboxdlib.models.comments.Comment.commentText) (<code>[str](#str) | None</code>) – 
- [**createdAt**](#lboxdlib.models.comments.Comment.createdAt) (<code>[str](#str) | None</code>) – 
- [**creationTimestamp**](#lboxdlib.models.comments.Comment.creationTimestamp) (<code>[int](#int) | None</code>) – 
- [**deleteUrl**](#lboxdlib.models.comments.Comment.deleteUrl) (<code>[str](#str) | None</code>) – 
- [**deleted**](#lboxdlib.models.comments.Comment.deleted) (<code>[bool](#bool)</code>) – 
- [**deletedBy**](#lboxdlib.models.comments.Comment.deletedBy) (<code>[str](#str) | None</code>) – 
- [**displayName**](#lboxdlib.models.comments.Comment.displayName) (<code>[str](#str) | None</code>) – 
- [**editUrl**](#lboxdlib.models.comments.Comment.editUrl) (<code>[str](#str) | None</code>) – 
- [**editWindowExpiry**](#lboxdlib.models.comments.Comment.editWindowExpiry) (<code>[int](#int) | None</code>) – 
- [**edited**](#lboxdlib.models.comments.Comment.edited) (<code>[bool](#bool)</code>) – 
- [**fullTextUrl**](#lboxdlib.models.comments.Comment.fullTextUrl) (<code>[str](#str) | None</code>) – 
- [**permalink**](#lboxdlib.models.comments.Comment.permalink) (<code>[str](#str) | None</code>) – 
- [**timestamp**](#lboxdlib.models.comments.Comment.timestamp) (<code>[int](#int) | None</code>) – 
- [**undeleteUrl**](#lboxdlib.models.comments.Comment.undeleteUrl) (<code>[str](#str) | None</code>) – 
- [**username**](#lboxdlib.models.comments.Comment.username) (<code>[str](#str) | None</code>) – 

###### `lboxdlib.models.comments.Comment.avatarUrl`

```python
avatarUrl: str | None = None
```

###### `lboxdlib.models.comments.Comment.commentHtml`

```python
commentHtml: str | None = None
```

###### `lboxdlib.models.comments.Comment.commentId`

```python
commentId: int | None = None
```

###### `lboxdlib.models.comments.Comment.commentText`

```python
commentText: str | None = None
```

###### `lboxdlib.models.comments.Comment.createdAt`

```python
createdAt: str | None = None
```

###### `lboxdlib.models.comments.Comment.creationTimestamp`

```python
creationTimestamp: int | None = None
```

###### `lboxdlib.models.comments.Comment.deleteUrl`

```python
deleteUrl: str | None = None
```

###### `lboxdlib.models.comments.Comment.deleted`

```python
deleted: bool = False
```

###### `lboxdlib.models.comments.Comment.deletedBy`

```python
deletedBy: str | None = None
```

###### `lboxdlib.models.comments.Comment.displayName`

```python
displayName: str | None = None
```

###### `lboxdlib.models.comments.Comment.editUrl`

```python
editUrl: str | None = None
```

###### `lboxdlib.models.comments.Comment.editWindowExpiry`

```python
editWindowExpiry: int | None = None
```

###### `lboxdlib.models.comments.Comment.edited`

```python
edited: bool = False
```

###### `lboxdlib.models.comments.Comment.from_dict`

```python
from_dict(data)
```

###### `lboxdlib.models.comments.Comment.fullTextUrl`

```python
fullTextUrl: str | None = None
```

###### `lboxdlib.models.comments.Comment.permalink`

```python
permalink: str | None = None
```

###### `lboxdlib.models.comments.Comment.timestamp`

```python
timestamp: int | None = None
```

###### `lboxdlib.models.comments.Comment.to_dict`

```python
to_dict()
```

###### `lboxdlib.models.comments.Comment.undeleteUrl`

```python
undeleteUrl: str | None = None
```

###### `lboxdlib.models.comments.Comment.username`

```python
username: str | None = None
```

##### `lboxdlib.models.comments.CommentCollection`

```python
CommentCollection(commentableType=None, owner=None, numComments=None, timestamp=None, comments=list())
```

Collection metadata plus comment records from a snapshot or delta.

``numComments`` is Letterboxd's active-comment count. ``comments`` may also
contain deleted tombstones, so the two values are intentionally independent.
``timestamp`` is present on the observed full comments-section snapshot but
not on observed delta fragments.

**Functions:**

- [**from_dict**](#lboxdlib.models.comments.CommentCollection.from_dict) – 
- [**to_dict**](#lboxdlib.models.comments.CommentCollection.to_dict) – 

**Attributes:**

- [**commentableType**](#lboxdlib.models.comments.CommentCollection.commentableType) (<code>[str](#str) | None</code>) – 
- [**comments**](#lboxdlib.models.comments.CommentCollection.comments) (<code>[list](#list)[[Comment](#lboxdlib.models.comments.Comment)]</code>) – 
- [**numComments**](#lboxdlib.models.comments.CommentCollection.numComments) (<code>[int](#int) | None</code>) – 
- [**owner**](#lboxdlib.models.comments.CommentCollection.owner) (<code>[str](#str) | None</code>) – 
- [**timestamp**](#lboxdlib.models.comments.CommentCollection.timestamp) (<code>[int](#int) | None</code>) – 

###### `lboxdlib.models.comments.CommentCollection.commentableType`

```python
commentableType: str | None = None
```

###### `lboxdlib.models.comments.CommentCollection.comments`

```python
comments: list[Comment] = field(default_factory=list)
```

###### `lboxdlib.models.comments.CommentCollection.from_dict`

```python
from_dict(data)
```

###### `lboxdlib.models.comments.CommentCollection.numComments`

```python
numComments: int | None = None
```

###### `lboxdlib.models.comments.CommentCollection.owner`

```python
owner: str | None = None
```

###### `lboxdlib.models.comments.CommentCollection.timestamp`

```python
timestamp: int | None = None
```

###### `lboxdlib.models.comments.CommentCollection.to_dict`

```python
to_dict()
```

#### `lboxdlib.models.tags`

Tag records shared by reviews and search results.

**Classes:**

- [**TagSummary**](#lboxdlib.models.tags.TagSummary) – A Letterboxd tag link and its display label.

##### `lboxdlib.models.tags.TagSummary`

```python
TagSummary(name, slug, url, owner=None)
```

A Letterboxd tag link and its display label.

**Functions:**

- [**from_dict**](#lboxdlib.models.tags.TagSummary.from_dict) – 
- [**to_dict**](#lboxdlib.models.tags.TagSummary.to_dict) – 

**Attributes:**

- [**name**](#lboxdlib.models.tags.TagSummary.name) (<code>[str](#str)</code>) – 
- [**owner**](#lboxdlib.models.tags.TagSummary.owner) (<code>[str](#str) | None</code>) – 
- [**slug**](#lboxdlib.models.tags.TagSummary.slug) (<code>[str](#str)</code>) – 
- [**url**](#lboxdlib.models.tags.TagSummary.url) (<code>[str](#str)</code>) – 

###### `lboxdlib.models.tags.TagSummary.from_dict`

```python
from_dict(data)
```

###### `lboxdlib.models.tags.TagSummary.name`

```python
name: str
```

###### `lboxdlib.models.tags.TagSummary.owner`

```python
owner: str | None = None
```

###### `lboxdlib.models.tags.TagSummary.slug`

```python
slug: str
```

###### `lboxdlib.models.tags.TagSummary.to_dict`

```python
to_dict()
```

###### `lboxdlib.models.tags.TagSummary.url`

```python
url: str
```

#### `lboxdlib.models.typedefs`

**Classes:**

- [**BatchListOperationRequest**](#lboxdlib.models.typedefs.BatchListOperationRequest) – 
- [**CreateListRequest**](#lboxdlib.models.typedefs.CreateListRequest) – 
- [**DiaryEntry**](#lboxdlib.models.typedefs.DiaryEntry) – One diary viewing, with ratings on the original integer 1–10 scale.
- [**FilmSummary**](#lboxdlib.models.typedefs.FilmSummary) – 
- [**Genre**](#lboxdlib.models.typedefs.Genre) – 
- [**ImageSet**](#lboxdlib.models.typedefs.ImageSet) – 
- [**ImageSize**](#lboxdlib.models.typedefs.ImageSize) – 
- [**Link**](#lboxdlib.models.typedefs.Link) – 
- [**ListCommand**](#lboxdlib.models.typedefs.ListCommand) – 
- [**ListPreviewEntry**](#lboxdlib.models.typedefs.ListPreviewEntry) – 
- [**ListRecord**](#lboxdlib.models.typedefs.ListRecord) – 
- [**ListResponse**](#lboxdlib.models.typedefs.ListResponse) – 
- [**MemberPosters**](#lboxdlib.models.typedefs.MemberPosters) – 
- [**MemberPronoun**](#lboxdlib.models.typedefs.MemberPronoun) – 
- [**MemberSummary**](#lboxdlib.models.typedefs.MemberSummary) – 
- [**PersonSummary**](#lboxdlib.models.typedefs.PersonSummary) – 
- [**ReviewSummary**](#lboxdlib.models.typedefs.ReviewSummary) – 

**Functions:**

- [**uid_from_poster**](#lboxdlib.models.typedefs.uid_from_poster) – Extract a Letterboxd film uid from a hydrated FilmSummary poster payload.

**Attributes:**

- [**ListAction**](#lboxdlib.models.typedefs.ListAction) – 
- [**SharePolicy**](#lboxdlib.models.typedefs.SharePolicy) – 

##### `lboxdlib.models.typedefs.BatchListOperationRequest`

```python
BatchListOperationRequest(entries)
```

**Functions:**

- [**from_dict**](#lboxdlib.models.typedefs.BatchListOperationRequest.from_dict) – 
- [**to_dict**](#lboxdlib.models.typedefs.BatchListOperationRequest.to_dict) – 

**Attributes:**

- [**entries**](#lboxdlib.models.typedefs.BatchListOperationRequest.entries) (<code>[List](#typing.List)[[ListCommand](#lboxdlib.models.typedefs.ListCommand)]</code>) – 

###### `lboxdlib.models.typedefs.BatchListOperationRequest.entries`

```python
entries: List[ListCommand]
```

###### `lboxdlib.models.typedefs.BatchListOperationRequest.from_dict`

```python
from_dict(data)
```

###### `lboxdlib.models.typedefs.BatchListOperationRequest.to_dict`

```python
to_dict()
```

##### `lboxdlib.models.typedefs.CreateListRequest`

```python
CreateListRequest(name, entries, published=False, sharePolicy='You', ranked=False, description='', tags=list())
```

**Functions:**

- [**from_dict**](#lboxdlib.models.typedefs.CreateListRequest.from_dict) – 
- [**to_dict**](#lboxdlib.models.typedefs.CreateListRequest.to_dict) – 

**Attributes:**

- [**description**](#lboxdlib.models.typedefs.CreateListRequest.description) (<code>[str](#str)</code>) – 
- [**entries**](#lboxdlib.models.typedefs.CreateListRequest.entries) (<code>[List](#typing.List)[[ListCommand](#lboxdlib.models.typedefs.ListCommand)]</code>) – 
- [**name**](#lboxdlib.models.typedefs.CreateListRequest.name) (<code>[str](#str)</code>) – 
- [**published**](#lboxdlib.models.typedefs.CreateListRequest.published) (<code>[bool](#bool)</code>) – 
- [**ranked**](#lboxdlib.models.typedefs.CreateListRequest.ranked) (<code>[bool](#bool)</code>) – 
- [**sharePolicy**](#lboxdlib.models.typedefs.CreateListRequest.sharePolicy) (<code>[SharePolicy](#lboxdlib.models.typedefs.SharePolicy)</code>) – 
- [**tags**](#lboxdlib.models.typedefs.CreateListRequest.tags) (<code>[List](#typing.List)[[str](#str)]</code>) – 

###### `lboxdlib.models.typedefs.CreateListRequest.description`

```python
description: str = ''
```

###### `lboxdlib.models.typedefs.CreateListRequest.entries`

```python
entries: List[ListCommand]
```

###### `lboxdlib.models.typedefs.CreateListRequest.from_dict`

```python
from_dict(data)
```

###### `lboxdlib.models.typedefs.CreateListRequest.name`

```python
name: str
```

###### `lboxdlib.models.typedefs.CreateListRequest.published`

```python
published: bool = False
```

###### `lboxdlib.models.typedefs.CreateListRequest.ranked`

```python
ranked: bool = False
```

###### `lboxdlib.models.typedefs.CreateListRequest.sharePolicy`

```python
sharePolicy: SharePolicy = 'You'
```

###### `lboxdlib.models.typedefs.CreateListRequest.tags`

```python
tags: List[str] = field(default_factory=list)
```

###### `lboxdlib.models.typedefs.CreateListRequest.to_dict`

```python
to_dict()
```

##### `lboxdlib.models.typedefs.DiaryEntry`

```python
DiaryEntry(viewing_id, owner, film_slug, film_lid=None, film_uid=None, rating=None, review=None, viewing_date=None, tags=None, watched=None, in_watchlist=None, film_name=None, film_year=None, viewing_uid=None, review_lid=None, url=None, review_url=None, rewatch=None, liked_film=None)
```

One diary viewing, with ratings on the original integer 1–10 scale.

``review_url`` links to written review content; a diary listing does not
supply that content in ``review``. Missing ratings are ``None``.

**Functions:**

- [**from_dict**](#lboxdlib.models.typedefs.DiaryEntry.from_dict) – 
- [**to_dict**](#lboxdlib.models.typedefs.DiaryEntry.to_dict) – 

**Attributes:**

- [**film_lid**](#lboxdlib.models.typedefs.DiaryEntry.film_lid) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**film_name**](#lboxdlib.models.typedefs.DiaryEntry.film_name) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**film_slug**](#lboxdlib.models.typedefs.DiaryEntry.film_slug) (<code>[str](#str)</code>) – 
- [**film_uid**](#lboxdlib.models.typedefs.DiaryEntry.film_uid) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**film_year**](#lboxdlib.models.typedefs.DiaryEntry.film_year) (<code>[Optional](#typing.Optional)[[int](#int)]</code>) – 
- [**in_watchlist**](#lboxdlib.models.typedefs.DiaryEntry.in_watchlist) (<code>[Optional](#typing.Optional)[[bool](#bool)]</code>) – 
- [**liked_film**](#lboxdlib.models.typedefs.DiaryEntry.liked_film) (<code>[Optional](#typing.Optional)[[bool](#bool)]</code>) – 
- [**owner**](#lboxdlib.models.typedefs.DiaryEntry.owner) (<code>[str](#str)</code>) – 
- [**rating**](#lboxdlib.models.typedefs.DiaryEntry.rating) (<code>[Optional](#typing.Optional)[[int](#int)]</code>) – 
- [**rating_stars**](#lboxdlib.models.typedefs.DiaryEntry.rating_stars) (<code>[Optional](#typing.Optional)[[float](#float)]</code>) – Return the rating on the 0.5–5 star scale, or None when unrated.
- [**review**](#lboxdlib.models.typedefs.DiaryEntry.review) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**review_lid**](#lboxdlib.models.typedefs.DiaryEntry.review_lid) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**review_url**](#lboxdlib.models.typedefs.DiaryEntry.review_url) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**rewatch**](#lboxdlib.models.typedefs.DiaryEntry.rewatch) (<code>[Optional](#typing.Optional)[[bool](#bool)]</code>) – 
- [**tags**](#lboxdlib.models.typedefs.DiaryEntry.tags) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**url**](#lboxdlib.models.typedefs.DiaryEntry.url) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**viewing_date**](#lboxdlib.models.typedefs.DiaryEntry.viewing_date) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**viewing_id**](#lboxdlib.models.typedefs.DiaryEntry.viewing_id) (<code>[int](#int)</code>) – 
- [**viewing_uid**](#lboxdlib.models.typedefs.DiaryEntry.viewing_uid) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**watched**](#lboxdlib.models.typedefs.DiaryEntry.watched) (<code>[Optional](#typing.Optional)[[bool](#bool)]</code>) – 

###### `lboxdlib.models.typedefs.DiaryEntry.film_lid`

```python
film_lid: Optional[str] = None
```

###### `lboxdlib.models.typedefs.DiaryEntry.film_name`

```python
film_name: Optional[str] = None
```

###### `lboxdlib.models.typedefs.DiaryEntry.film_slug`

```python
film_slug: str
```

###### `lboxdlib.models.typedefs.DiaryEntry.film_uid`

```python
film_uid: Optional[str] = None
```

###### `lboxdlib.models.typedefs.DiaryEntry.film_year`

```python
film_year: Optional[int] = None
```

###### `lboxdlib.models.typedefs.DiaryEntry.from_dict`

```python
from_dict(data)
```

###### `lboxdlib.models.typedefs.DiaryEntry.in_watchlist`

```python
in_watchlist: Optional[bool] = None
```

###### `lboxdlib.models.typedefs.DiaryEntry.liked_film`

```python
liked_film: Optional[bool] = None
```

###### `lboxdlib.models.typedefs.DiaryEntry.owner`

```python
owner: str
```

###### `lboxdlib.models.typedefs.DiaryEntry.rating`

```python
rating: Optional[int] = None
```

###### `lboxdlib.models.typedefs.DiaryEntry.rating_stars`

```python
rating_stars: Optional[float]
```

Return the rating on the 0.5–5 star scale, or None when unrated.

###### `lboxdlib.models.typedefs.DiaryEntry.review`

```python
review: Optional[str] = None
```

###### `lboxdlib.models.typedefs.DiaryEntry.review_lid`

```python
review_lid: Optional[str] = None
```

###### `lboxdlib.models.typedefs.DiaryEntry.review_url`

```python
review_url: Optional[str] = None
```

###### `lboxdlib.models.typedefs.DiaryEntry.rewatch`

```python
rewatch: Optional[bool] = None
```

###### `lboxdlib.models.typedefs.DiaryEntry.tags`

```python
tags: Optional[str] = None
```

###### `lboxdlib.models.typedefs.DiaryEntry.to_dict`

```python
to_dict()
```

###### `lboxdlib.models.typedefs.DiaryEntry.url`

```python
url: Optional[str] = None
```

###### `lboxdlib.models.typedefs.DiaryEntry.viewing_date`

```python
viewing_date: Optional[str] = None
```

###### `lboxdlib.models.typedefs.DiaryEntry.viewing_id`

```python
viewing_id: int
```

###### `lboxdlib.models.typedefs.DiaryEntry.viewing_uid`

```python
viewing_uid: Optional[str] = None
```

###### `lboxdlib.models.typedefs.DiaryEntry.watched`

```python
watched: Optional[bool] = None
```

##### `lboxdlib.models.typedefs.FilmSummary`

```python
FilmSummary(lid, name, uid=None, link=None, releaseYear=None, runTime=None, rating=None, poster=None, directors=list(), genres=list(), links=list(), omdb_plot=None, omdb=None, tmdb=None)
```

**Functions:**

- [**from_dict**](#lboxdlib.models.typedefs.FilmSummary.from_dict) – 
- [**from_soup**](#lboxdlib.models.typedefs.FilmSummary.from_soup) – 
- [**is_director**](#lboxdlib.models.typedefs.FilmSummary.is_director) – 
- [**is_genre**](#lboxdlib.models.typedefs.FilmSummary.is_genre) – 
- [**to_dict**](#lboxdlib.models.typedefs.FilmSummary.to_dict) – 

**Attributes:**

- [**directors**](#lboxdlib.models.typedefs.FilmSummary.directors) (<code>[List](#typing.List)[[PersonSummary](#lboxdlib.models.typedefs.PersonSummary)]</code>) – 
- [**display_title**](#lboxdlib.models.typedefs.FilmSummary.display_title) (<code>[str](#str)</code>) – 
- [**filmId**](#lboxdlib.models.typedefs.FilmSummary.filmId) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**film_id**](#lboxdlib.models.typedefs.FilmSummary.film_id) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**film_uid_url**](#lboxdlib.models.typedefs.FilmSummary.film_uid_url) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**genres**](#lboxdlib.models.typedefs.FilmSummary.genres) (<code>[List](#typing.List)[[Genre](#lboxdlib.models.typedefs.Genre)]</code>) – 
- [**imdb_id**](#lboxdlib.models.typedefs.FilmSummary.imdb_id) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**lid**](#lboxdlib.models.typedefs.FilmSummary.lid) (<code>[str](#str)</code>) – 
- [**link**](#lboxdlib.models.typedefs.FilmSummary.link) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**links**](#lboxdlib.models.typedefs.FilmSummary.links) (<code>[List](#typing.List)[[Link](#lboxdlib.models.typedefs.Link)]</code>) – 
- [**name**](#lboxdlib.models.typedefs.FilmSummary.name) (<code>[str](#str)</code>) – 
- [**omdb**](#lboxdlib.models.typedefs.FilmSummary.omdb) (<code>[Optional](#typing.Optional)[[Dict](#typing.Dict)[[str](#str), [Any](#typing.Any)]]</code>) – 
- [**omdb_plot**](#lboxdlib.models.typedefs.FilmSummary.omdb_plot) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**poster**](#lboxdlib.models.typedefs.FilmSummary.poster) (<code>[Optional](#typing.Optional)[[ImageSet](#lboxdlib.models.typedefs.ImageSet)]</code>) – 
- [**rating**](#lboxdlib.models.typedefs.FilmSummary.rating) (<code>[Optional](#typing.Optional)[[float](#float)]</code>) – 
- [**releaseYear**](#lboxdlib.models.typedefs.FilmSummary.releaseYear) (<code>[Optional](#typing.Optional)[[int](#int)]</code>) – 
- [**runTime**](#lboxdlib.models.typedefs.FilmSummary.runTime) (<code>[Optional](#typing.Optional)[[int](#int)]</code>) – 
- [**runtime**](#lboxdlib.models.typedefs.FilmSummary.runtime) (<code>[Optional](#typing.Optional)[[int](#int)]</code>) – 
- [**slug**](#lboxdlib.models.typedefs.FilmSummary.slug) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**title**](#lboxdlib.models.typedefs.FilmSummary.title) (<code>[str](#str)</code>) – 
- [**tmdb**](#lboxdlib.models.typedefs.FilmSummary.tmdb) (<code>[Optional](#typing.Optional)[[Dict](#typing.Dict)[[str](#str), [Any](#typing.Any)]]</code>) – 
- [**tmdb_id**](#lboxdlib.models.typedefs.FilmSummary.tmdb_id) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**uid**](#lboxdlib.models.typedefs.FilmSummary.uid) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**url**](#lboxdlib.models.typedefs.FilmSummary.url) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**year**](#lboxdlib.models.typedefs.FilmSummary.year) (<code>[Optional](#typing.Optional)[[int](#int)]</code>) – 

###### `lboxdlib.models.typedefs.FilmSummary.directors`

```python
directors: List[PersonSummary] = field(default_factory=list)
```

###### `lboxdlib.models.typedefs.FilmSummary.display_title`

```python
display_title: str
```

###### `lboxdlib.models.typedefs.FilmSummary.filmId`

```python
filmId: Optional[str]
```

###### `lboxdlib.models.typedefs.FilmSummary.film_id`

```python
film_id: Optional[str]
```

###### `lboxdlib.models.typedefs.FilmSummary.film_uid_url`

```python
film_uid_url: Optional[str]
```

###### `lboxdlib.models.typedefs.FilmSummary.from_dict`

```python
from_dict(data)
```

###### `lboxdlib.models.typedefs.FilmSummary.from_soup`

```python
from_soup(tag)
```

###### `lboxdlib.models.typedefs.FilmSummary.genres`

```python
genres: List[Genre] = field(default_factory=list)
```

###### `lboxdlib.models.typedefs.FilmSummary.imdb_id`

```python
imdb_id: Optional[str]
```

###### `lboxdlib.models.typedefs.FilmSummary.is_director`

```python
is_director(director)
```

###### `lboxdlib.models.typedefs.FilmSummary.is_genre`

```python
is_genre(gen)
```

###### `lboxdlib.models.typedefs.FilmSummary.lid`

```python
lid: str
```

###### `lboxdlib.models.typedefs.FilmSummary.link`

```python
link: Optional[str] = None
```

###### `lboxdlib.models.typedefs.FilmSummary.links`

```python
links: List[Link] = field(default_factory=list)
```

###### `lboxdlib.models.typedefs.FilmSummary.name`

```python
name: str
```

###### `lboxdlib.models.typedefs.FilmSummary.omdb`

```python
omdb: Optional[Dict[str, Any]] = None
```

###### `lboxdlib.models.typedefs.FilmSummary.omdb_plot`

```python
omdb_plot: Optional[str] = None
```

###### `lboxdlib.models.typedefs.FilmSummary.poster`

```python
poster: Optional[ImageSet] = None
```

###### `lboxdlib.models.typedefs.FilmSummary.rating`

```python
rating: Optional[float] = None
```

###### `lboxdlib.models.typedefs.FilmSummary.releaseYear`

```python
releaseYear: Optional[int] = None
```

###### `lboxdlib.models.typedefs.FilmSummary.runTime`

```python
runTime: Optional[int] = None
```

###### `lboxdlib.models.typedefs.FilmSummary.runtime`

```python
runtime: Optional[int]
```

###### `lboxdlib.models.typedefs.FilmSummary.slug`

```python
slug: Optional[str]
```

###### `lboxdlib.models.typedefs.FilmSummary.title`

```python
title: str
```

###### `lboxdlib.models.typedefs.FilmSummary.tmdb`

```python
tmdb: Optional[Dict[str, Any]] = None
```

###### `lboxdlib.models.typedefs.FilmSummary.tmdb_id`

```python
tmdb_id: Optional[str]
```

###### `lboxdlib.models.typedefs.FilmSummary.to_dict`

```python
to_dict()
```

###### `lboxdlib.models.typedefs.FilmSummary.uid`

```python
uid: Optional[str] = None
```

###### `lboxdlib.models.typedefs.FilmSummary.url`

```python
url: Optional[str]
```

###### `lboxdlib.models.typedefs.FilmSummary.year`

```python
year: Optional[int]
```

##### `lboxdlib.models.typedefs.Genre`

```python
Genre(lid, name)
```

**Functions:**

- [**from_dict**](#lboxdlib.models.typedefs.Genre.from_dict) – 
- [**to_dict**](#lboxdlib.models.typedefs.Genre.to_dict) – 

**Attributes:**

- [**lid**](#lboxdlib.models.typedefs.Genre.lid) (<code>[str](#str)</code>) – 
- [**name**](#lboxdlib.models.typedefs.Genre.name) (<code>[str](#str)</code>) – 

###### `lboxdlib.models.typedefs.Genre.from_dict`

```python
from_dict(data)
```

###### `lboxdlib.models.typedefs.Genre.lid`

```python
lid: str
```

###### `lboxdlib.models.typedefs.Genre.name`

```python
name: str
```

###### `lboxdlib.models.typedefs.Genre.to_dict`

```python
to_dict()
```

##### `lboxdlib.models.typedefs.ImageSet`

```python
ImageSet(sizes=list())
```

**Functions:**

- [**from_dict**](#lboxdlib.models.typedefs.ImageSet.from_dict) – 
- [**to_dict**](#lboxdlib.models.typedefs.ImageSet.to_dict) – 

**Attributes:**

- [**sizes**](#lboxdlib.models.typedefs.ImageSet.sizes) (<code>[List](#typing.List)[[ImageSize](#lboxdlib.models.typedefs.ImageSize)]</code>) – 

###### `lboxdlib.models.typedefs.ImageSet.from_dict`

```python
from_dict(data)
```

###### `lboxdlib.models.typedefs.ImageSet.sizes`

```python
sizes: List[ImageSize] = field(default_factory=list)
```

###### `lboxdlib.models.typedefs.ImageSet.to_dict`

```python
to_dict()
```

##### `lboxdlib.models.typedefs.ImageSize`

```python
ImageSize(width, height, url)
```

**Functions:**

- [**from_dict**](#lboxdlib.models.typedefs.ImageSize.from_dict) – 
- [**to_dict**](#lboxdlib.models.typedefs.ImageSize.to_dict) – 

**Attributes:**

- [**height**](#lboxdlib.models.typedefs.ImageSize.height) (<code>[int](#int)</code>) – 
- [**url**](#lboxdlib.models.typedefs.ImageSize.url) (<code>[str](#str)</code>) – 
- [**width**](#lboxdlib.models.typedefs.ImageSize.width) (<code>[int](#int)</code>) – 

###### `lboxdlib.models.typedefs.ImageSize.from_dict`

```python
from_dict(data)
```

###### `lboxdlib.models.typedefs.ImageSize.height`

```python
height: int
```

###### `lboxdlib.models.typedefs.ImageSize.to_dict`

```python
to_dict()
```

###### `lboxdlib.models.typedefs.ImageSize.url`

```python
url: str
```

###### `lboxdlib.models.typedefs.ImageSize.width`

```python
width: int
```

##### `lboxdlib.models.typedefs.Link`

```python
Link(type, id, url)
```

**Functions:**

- [**from_dict**](#lboxdlib.models.typedefs.Link.from_dict) – 
- [**to_dict**](#lboxdlib.models.typedefs.Link.to_dict) – 

**Attributes:**

- [**id**](#lboxdlib.models.typedefs.Link.id) (<code>[str](#str)</code>) – 
- [**type**](#lboxdlib.models.typedefs.Link.type) (<code>[str](#str)</code>) – 
- [**url**](#lboxdlib.models.typedefs.Link.url) (<code>[str](#str)</code>) – 

###### `lboxdlib.models.typedefs.Link.from_dict`

```python
from_dict(data)
```

###### `lboxdlib.models.typedefs.Link.id`

```python
id: str
```

###### `lboxdlib.models.typedefs.Link.to_dict`

```python
to_dict()
```

###### `lboxdlib.models.typedefs.Link.type`

```python
type: str
```

###### `lboxdlib.models.typedefs.Link.url`

```python
url: str
```

##### `lboxdlib.models.typedefs.ListAction`

```python
ListAction = Literal['ADD', 'DELETE', 'UPDATE']
```

##### `lboxdlib.models.typedefs.ListCommand`

```python
ListCommand(action, film=None, position=None, newPosition=None)
```

**Functions:**

- [**from_dict**](#lboxdlib.models.typedefs.ListCommand.from_dict) – 
- [**to_dict**](#lboxdlib.models.typedefs.ListCommand.to_dict) – 

**Attributes:**

- [**action**](#lboxdlib.models.typedefs.ListCommand.action) (<code>[ListAction](#lboxdlib.models.typedefs.ListAction)</code>) – 
- [**film**](#lboxdlib.models.typedefs.ListCommand.film) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**newPosition**](#lboxdlib.models.typedefs.ListCommand.newPosition) (<code>[Optional](#typing.Optional)[[int](#int)]</code>) – 
- [**position**](#lboxdlib.models.typedefs.ListCommand.position) (<code>[Optional](#typing.Optional)[[int](#int)]</code>) – 

###### `lboxdlib.models.typedefs.ListCommand.action`

```python
action: ListAction
```

###### `lboxdlib.models.typedefs.ListCommand.film`

```python
film: Optional[str] = None
```

###### `lboxdlib.models.typedefs.ListCommand.from_dict`

```python
from_dict(data)
```

###### `lboxdlib.models.typedefs.ListCommand.newPosition`

```python
newPosition: Optional[int] = None
```

###### `lboxdlib.models.typedefs.ListCommand.position`

```python
position: Optional[int] = None
```

###### `lboxdlib.models.typedefs.ListCommand.to_dict`

```python
to_dict()
```

##### `lboxdlib.models.typedefs.ListPreviewEntry`

```python
ListPreviewEntry(film)
```

**Functions:**

- [**from_dict**](#lboxdlib.models.typedefs.ListPreviewEntry.from_dict) – 
- [**to_dict**](#lboxdlib.models.typedefs.ListPreviewEntry.to_dict) – 

**Attributes:**

- [**film**](#lboxdlib.models.typedefs.ListPreviewEntry.film) (<code>[FilmSummary](#lboxdlib.models.typedefs.FilmSummary)</code>) – 

###### `lboxdlib.models.typedefs.ListPreviewEntry.film`

```python
film: FilmSummary
```

###### `lboxdlib.models.typedefs.ListPreviewEntry.from_dict`

```python
from_dict(data)
```

###### `lboxdlib.models.typedefs.ListPreviewEntry.to_dict`

```python
to_dict()
```

##### `lboxdlib.models.typedefs.ListRecord`

```python
ListRecord(lid, name, filmCount, published, ranked, descriptionLbml=None, description=None, tags=list(), whenCreated=None, whenUpdated=None, sharePolicy=None, previewEntries=list(), links=list())
```

**Functions:**

- [**from_dict**](#lboxdlib.models.typedefs.ListRecord.from_dict) – 
- [**to_dict**](#lboxdlib.models.typedefs.ListRecord.to_dict) – 

**Attributes:**

- [**description**](#lboxdlib.models.typedefs.ListRecord.description) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**descriptionLbml**](#lboxdlib.models.typedefs.ListRecord.descriptionLbml) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**filmCount**](#lboxdlib.models.typedefs.ListRecord.filmCount) (<code>[int](#int)</code>) – 
- [**lid**](#lboxdlib.models.typedefs.ListRecord.lid) (<code>[str](#str)</code>) – 
- [**links**](#lboxdlib.models.typedefs.ListRecord.links) (<code>[List](#typing.List)[[Link](#lboxdlib.models.typedefs.Link)]</code>) – 
- [**name**](#lboxdlib.models.typedefs.ListRecord.name) (<code>[str](#str)</code>) – 
- [**previewEntries**](#lboxdlib.models.typedefs.ListRecord.previewEntries) (<code>[List](#typing.List)[[ListPreviewEntry](#lboxdlib.models.typedefs.ListPreviewEntry)]</code>) – 
- [**published**](#lboxdlib.models.typedefs.ListRecord.published) (<code>[bool](#bool)</code>) – 
- [**ranked**](#lboxdlib.models.typedefs.ListRecord.ranked) (<code>[bool](#bool)</code>) – 
- [**sharePolicy**](#lboxdlib.models.typedefs.ListRecord.sharePolicy) (<code>[Optional](#typing.Optional)[[SharePolicy](#lboxdlib.models.typedefs.SharePolicy)]</code>) – 
- [**tags**](#lboxdlib.models.typedefs.ListRecord.tags) (<code>[List](#typing.List)[[str](#str)]</code>) – 
- [**url**](#lboxdlib.models.typedefs.ListRecord.url) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**whenCreated**](#lboxdlib.models.typedefs.ListRecord.whenCreated) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**whenUpdated**](#lboxdlib.models.typedefs.ListRecord.whenUpdated) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 

###### `lboxdlib.models.typedefs.ListRecord.description`

```python
description: Optional[str] = None
```

###### `lboxdlib.models.typedefs.ListRecord.descriptionLbml`

```python
descriptionLbml: Optional[str] = None
```

###### `lboxdlib.models.typedefs.ListRecord.filmCount`

```python
filmCount: int
```

###### `lboxdlib.models.typedefs.ListRecord.from_dict`

```python
from_dict(data)
```

###### `lboxdlib.models.typedefs.ListRecord.lid`

```python
lid: str
```

###### `lboxdlib.models.typedefs.ListRecord.links`

```python
links: List[Link] = field(default_factory=list)
```

###### `lboxdlib.models.typedefs.ListRecord.name`

```python
name: str
```

###### `lboxdlib.models.typedefs.ListRecord.previewEntries`

```python
previewEntries: List[ListPreviewEntry] = field(default_factory=list)
```

###### `lboxdlib.models.typedefs.ListRecord.published`

```python
published: bool
```

###### `lboxdlib.models.typedefs.ListRecord.ranked`

```python
ranked: bool
```

###### `lboxdlib.models.typedefs.ListRecord.sharePolicy`

```python
sharePolicy: Optional[SharePolicy] = None
```

###### `lboxdlib.models.typedefs.ListRecord.tags`

```python
tags: List[str] = field(default_factory=list)
```

###### `lboxdlib.models.typedefs.ListRecord.to_dict`

```python
to_dict()
```

###### `lboxdlib.models.typedefs.ListRecord.url`

```python
url: Optional[str]
```

###### `lboxdlib.models.typedefs.ListRecord.whenCreated`

```python
whenCreated: Optional[str] = None
```

###### `lboxdlib.models.typedefs.ListRecord.whenUpdated`

```python
whenUpdated: Optional[str] = None
```

##### `lboxdlib.models.typedefs.ListResponse`

```python
ListResponse(data, messages=list())
```

**Functions:**

- [**from_dict**](#lboxdlib.models.typedefs.ListResponse.from_dict) – 
- [**to_dict**](#lboxdlib.models.typedefs.ListResponse.to_dict) – 

**Attributes:**

- [**data**](#lboxdlib.models.typedefs.ListResponse.data) (<code>[ListRecord](#lboxdlib.models.typedefs.ListRecord)</code>) – 
- [**messages**](#lboxdlib.models.typedefs.ListResponse.messages) (<code>[List](#typing.List)[[Any](#typing.Any)]</code>) – 

###### `lboxdlib.models.typedefs.ListResponse.data`

```python
data: ListRecord
```

###### `lboxdlib.models.typedefs.ListResponse.from_dict`

```python
from_dict(payload)
```

###### `lboxdlib.models.typedefs.ListResponse.messages`

```python
messages: List[Any] = field(default_factory=list)
```

###### `lboxdlib.models.typedefs.ListResponse.to_dict`

```python
to_dict()
```

##### `lboxdlib.models.typedefs.MemberPosters`

Bases: <code>[Enum](#enum.Enum)</code>

**Attributes:**

- [**ANY**](#lboxdlib.models.typedefs.MemberPosters.ANY) – 
- [**NO**](#lboxdlib.models.typedefs.MemberPosters.NO) – 
- [**THEIR**](#lboxdlib.models.typedefs.MemberPosters.THEIR) – 
- [**YOUR**](#lboxdlib.models.typedefs.MemberPosters.YOUR) – 

###### `lboxdlib.models.typedefs.MemberPosters.ANY`

```python
ANY = 'Any'
```

###### `lboxdlib.models.typedefs.MemberPosters.NO`

```python
NO = 'No'
```

###### `lboxdlib.models.typedefs.MemberPosters.THEIR`

```python
THEIR = 'Only their'
```

###### `lboxdlib.models.typedefs.MemberPosters.YOUR`

```python
YOUR = 'Only your'
```

##### `lboxdlib.models.typedefs.MemberPronoun`

Bases: <code>[Enum](#enum.Enum)</code>

**Attributes:**

- [**HE_HIS**](#lboxdlib.models.typedefs.MemberPronoun.HE_HIS) – 
- [**HE_THEIR**](#lboxdlib.models.typedefs.MemberPronoun.HE_THEIR) – 
- [**IT_ITS**](#lboxdlib.models.typedefs.MemberPronoun.IT_ITS) – 
- [**SHE_HER**](#lboxdlib.models.typedefs.MemberPronoun.SHE_HER) – 
- [**SHE_THEIR**](#lboxdlib.models.typedefs.MemberPronoun.SHE_THEIR) – 
- [**THEY_THEIR**](#lboxdlib.models.typedefs.MemberPronoun.THEY_THEIR) – 
- [**XE_XYR**](#lboxdlib.models.typedefs.MemberPronoun.XE_XYR) – 
- [**ZE_HIR**](#lboxdlib.models.typedefs.MemberPronoun.ZE_HIR) – 
- [**ZE_ZIR**](#lboxdlib.models.typedefs.MemberPronoun.ZE_ZIR) – 

###### `lboxdlib.models.typedefs.MemberPronoun.HE_HIS`

```python
HE_HIS = 'he/his'
```

###### `lboxdlib.models.typedefs.MemberPronoun.HE_THEIR`

```python
HE_THEIR = 'he/their'
```

###### `lboxdlib.models.typedefs.MemberPronoun.IT_ITS`

```python
IT_ITS = 'it/its'
```

###### `lboxdlib.models.typedefs.MemberPronoun.SHE_HER`

```python
SHE_HER = 'she/her'
```

###### `lboxdlib.models.typedefs.MemberPronoun.SHE_THEIR`

```python
SHE_THEIR = 'she/their'
```

###### `lboxdlib.models.typedefs.MemberPronoun.THEY_THEIR`

```python
THEY_THEIR = 'they/their'
```

###### `lboxdlib.models.typedefs.MemberPronoun.XE_XYR`

```python
XE_XYR = 'xe/xyr'
```

###### `lboxdlib.models.typedefs.MemberPronoun.ZE_HIR`

```python
ZE_HIR = 'ze/hir'
```

###### `lboxdlib.models.typedefs.MemberPronoun.ZE_ZIR`

```python
ZE_ZIR = 'ze/zir'
```

##### `lboxdlib.models.typedefs.MemberSummary`

```python
MemberSummary(username, givenName, familyName, slug, location, website, bio, pronoun=MemberPronoun.THEY_THEIR, posters=MemberPosters.NO, includeInMembers=True, adultContent=False, avatarUrl=None)
```

**Functions:**

- [**from_dict**](#lboxdlib.models.typedefs.MemberSummary.from_dict) – 
- [**to_dict**](#lboxdlib.models.typedefs.MemberSummary.to_dict) – 

**Attributes:**

- [**adultContent**](#lboxdlib.models.typedefs.MemberSummary.adultContent) (<code>[bool](#bool)</code>) – 
- [**avatarUrl**](#lboxdlib.models.typedefs.MemberSummary.avatarUrl) (<code>[str](#str) | None</code>) – 
- [**bio**](#lboxdlib.models.typedefs.MemberSummary.bio) (<code>[str](#str) | None</code>) – 
- [**displayName**](#lboxdlib.models.typedefs.MemberSummary.displayName) (<code>[str](#str)</code>) – 
- [**familyName**](#lboxdlib.models.typedefs.MemberSummary.familyName) (<code>[str](#str) | None</code>) – 
- [**givenName**](#lboxdlib.models.typedefs.MemberSummary.givenName) (<code>[str](#str) | None</code>) – 
- [**includeInMembers**](#lboxdlib.models.typedefs.MemberSummary.includeInMembers) (<code>[bool](#bool)</code>) – 
- [**location**](#lboxdlib.models.typedefs.MemberSummary.location) (<code>[str](#str)</code>) – 
- [**name**](#lboxdlib.models.typedefs.MemberSummary.name) (<code>[str](#str)</code>) – 
- [**posters**](#lboxdlib.models.typedefs.MemberSummary.posters) (<code>[MemberPosters](#lboxdlib.models.typedefs.MemberPosters)</code>) – 
- [**pronoun**](#lboxdlib.models.typedefs.MemberSummary.pronoun) (<code>[MemberPronoun](#lboxdlib.models.typedefs.MemberPronoun)</code>) – 
- [**slug**](#lboxdlib.models.typedefs.MemberSummary.slug) (<code>[str](#str)</code>) – 
- [**url**](#lboxdlib.models.typedefs.MemberSummary.url) (<code>[str](#str)</code>) – 
- [**username**](#lboxdlib.models.typedefs.MemberSummary.username) (<code>[str](#str)</code>) – 
- [**website**](#lboxdlib.models.typedefs.MemberSummary.website) (<code>[str](#str) | None</code>) – 

###### `lboxdlib.models.typedefs.MemberSummary.adultContent`

```python
adultContent: bool = False
```

###### `lboxdlib.models.typedefs.MemberSummary.avatarUrl`

```python
avatarUrl: str | None = None
```

###### `lboxdlib.models.typedefs.MemberSummary.bio`

```python
bio: str | None
```

###### `lboxdlib.models.typedefs.MemberSummary.displayName`

```python
displayName: str
```

###### `lboxdlib.models.typedefs.MemberSummary.familyName`

```python
familyName: str | None
```

###### `lboxdlib.models.typedefs.MemberSummary.from_dict`

```python
from_dict(data)
```

###### `lboxdlib.models.typedefs.MemberSummary.givenName`

```python
givenName: str | None
```

###### `lboxdlib.models.typedefs.MemberSummary.includeInMembers`

```python
includeInMembers: bool = True
```

###### `lboxdlib.models.typedefs.MemberSummary.location`

```python
location: str
```

###### `lboxdlib.models.typedefs.MemberSummary.name`

```python
name: str
```

###### `lboxdlib.models.typedefs.MemberSummary.posters`

```python
posters: MemberPosters = MemberPosters.NO
```

###### `lboxdlib.models.typedefs.MemberSummary.pronoun`

```python
pronoun: MemberPronoun = MemberPronoun.THEY_THEIR
```

###### `lboxdlib.models.typedefs.MemberSummary.slug`

```python
slug: str
```

###### `lboxdlib.models.typedefs.MemberSummary.to_dict`

```python
to_dict()
```

###### `lboxdlib.models.typedefs.MemberSummary.url`

```python
url: str
```

###### `lboxdlib.models.typedefs.MemberSummary.username`

```python
username: str
```

###### `lboxdlib.models.typedefs.MemberSummary.website`

```python
website: str | None
```

##### `lboxdlib.models.typedefs.PersonSummary`

```python
PersonSummary(lid, name, tmdbid=None, poster=None)
```

**Functions:**

- [**from_dict**](#lboxdlib.models.typedefs.PersonSummary.from_dict) – 
- [**to_dict**](#lboxdlib.models.typedefs.PersonSummary.to_dict) – 

**Attributes:**

- [**lid**](#lboxdlib.models.typedefs.PersonSummary.lid) (<code>[str](#str)</code>) – 
- [**name**](#lboxdlib.models.typedefs.PersonSummary.name) (<code>[str](#str)</code>) – 
- [**poster**](#lboxdlib.models.typedefs.PersonSummary.poster) (<code>[Optional](#typing.Optional)[[ImageSet](#lboxdlib.models.typedefs.ImageSet)]</code>) – 
- [**tmdbid**](#lboxdlib.models.typedefs.PersonSummary.tmdbid) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 

###### `lboxdlib.models.typedefs.PersonSummary.from_dict`

```python
from_dict(data)
```

###### `lboxdlib.models.typedefs.PersonSummary.lid`

```python
lid: str
```

###### `lboxdlib.models.typedefs.PersonSummary.name`

```python
name: str
```

###### `lboxdlib.models.typedefs.PersonSummary.poster`

```python
poster: Optional[ImageSet] = None
```

###### `lboxdlib.models.typedefs.PersonSummary.tmdbid`

```python
tmdbid: Optional[str] = None
```

###### `lboxdlib.models.typedefs.PersonSummary.to_dict`

```python
to_dict()
```

##### `lboxdlib.models.typedefs.ReviewSummary`

```python
ReviewSummary(owner, ownerDisplayName, filmSlug, filmName, filmYear=None, filmLid=None, filmUid=None, viewingUid=None, viewingId=None, reviewLid=None, reviewUrl=None, reviewsUrl=None, reviewCountForFilm=None, isNumberedReview=False, date=None, viewingAction=None, rating=None, ratingText=None, likedFilm=False, reviewText=None, reviewHtml=None, fullTextUrl=None, likesCount=None, likesUrl=None, commentsCount=None, commentsUrl=None, tags=list(), tagDetails=list(), isFullReview=False)
```

**Functions:**

- [**from_dict**](#lboxdlib.models.typedefs.ReviewSummary.from_dict) – 
- [**to_dict**](#lboxdlib.models.typedefs.ReviewSummary.to_dict) – 

**Attributes:**

- [**commentsCount**](#lboxdlib.models.typedefs.ReviewSummary.commentsCount) (<code>[int](#int) | None</code>) – 
- [**commentsUrl**](#lboxdlib.models.typedefs.ReviewSummary.commentsUrl) (<code>[str](#str) | None</code>) – 
- [**date**](#lboxdlib.models.typedefs.ReviewSummary.date) (<code>[str](#str) | None</code>) – 
- [**filmLid**](#lboxdlib.models.typedefs.ReviewSummary.filmLid) (<code>[str](#str) | None</code>) – 
- [**filmName**](#lboxdlib.models.typedefs.ReviewSummary.filmName) (<code>[str](#str) | None</code>) – 
- [**filmSlug**](#lboxdlib.models.typedefs.ReviewSummary.filmSlug) (<code>[str](#str) | None</code>) – 
- [**filmUid**](#lboxdlib.models.typedefs.ReviewSummary.filmUid) (<code>[str](#str) | None</code>) – 
- [**filmYear**](#lboxdlib.models.typedefs.ReviewSummary.filmYear) (<code>[int](#int) | None</code>) – 
- [**fullTextUrl**](#lboxdlib.models.typedefs.ReviewSummary.fullTextUrl) (<code>[str](#str) | None</code>) – 
- [**isFullReview**](#lboxdlib.models.typedefs.ReviewSummary.isFullReview) (<code>[bool](#bool)</code>) – 
- [**isNumberedReview**](#lboxdlib.models.typedefs.ReviewSummary.isNumberedReview) (<code>[bool](#bool)</code>) – 
- [**likedFilm**](#lboxdlib.models.typedefs.ReviewSummary.likedFilm) (<code>[bool](#bool)</code>) – 
- [**likesCount**](#lboxdlib.models.typedefs.ReviewSummary.likesCount) (<code>[int](#int) | None</code>) – 
- [**likesUrl**](#lboxdlib.models.typedefs.ReviewSummary.likesUrl) (<code>[str](#str) | None</code>) – 
- [**owner**](#lboxdlib.models.typedefs.ReviewSummary.owner) (<code>[str](#str) | None</code>) – 
- [**ownerDisplayName**](#lboxdlib.models.typedefs.ReviewSummary.ownerDisplayName) (<code>[str](#str) | None</code>) – 
- [**rating**](#lboxdlib.models.typedefs.ReviewSummary.rating) (<code>[float](#float) | None</code>) – 
- [**ratingText**](#lboxdlib.models.typedefs.ReviewSummary.ratingText) (<code>[str](#str) | None</code>) – 
- [**reviewCountForFilm**](#lboxdlib.models.typedefs.ReviewSummary.reviewCountForFilm) (<code>[int](#int) | None</code>) – 
- [**reviewHtml**](#lboxdlib.models.typedefs.ReviewSummary.reviewHtml) (<code>[str](#str) | None</code>) – 
- [**reviewLid**](#lboxdlib.models.typedefs.ReviewSummary.reviewLid) (<code>[str](#str) | None</code>) – 
- [**reviewText**](#lboxdlib.models.typedefs.ReviewSummary.reviewText) (<code>[str](#str) | None</code>) – 
- [**reviewUrl**](#lboxdlib.models.typedefs.ReviewSummary.reviewUrl) (<code>[str](#str) | None</code>) – 
- [**reviewsUrl**](#lboxdlib.models.typedefs.ReviewSummary.reviewsUrl) (<code>[str](#str) | None</code>) – 
- [**tagDetails**](#lboxdlib.models.typedefs.ReviewSummary.tagDetails) (<code>[list](#list)[[TagSummary](#lboxdlib.models.tags.TagSummary)]</code>) – 
- [**tags**](#lboxdlib.models.typedefs.ReviewSummary.tags) (<code>[list](#list)[[str](#str)]</code>) – 
- [**viewingAction**](#lboxdlib.models.typedefs.ReviewSummary.viewingAction) (<code>[str](#str) | None</code>) – 
- [**viewingId**](#lboxdlib.models.typedefs.ReviewSummary.viewingId) (<code>[int](#int) | None</code>) – 
- [**viewingUid**](#lboxdlib.models.typedefs.ReviewSummary.viewingUid) (<code>[str](#str) | None</code>) – 

###### `lboxdlib.models.typedefs.ReviewSummary.commentsCount`

```python
commentsCount: int | None = None
```

###### `lboxdlib.models.typedefs.ReviewSummary.commentsUrl`

```python
commentsUrl: str | None = None
```

###### `lboxdlib.models.typedefs.ReviewSummary.date`

```python
date: str | None = None
```

###### `lboxdlib.models.typedefs.ReviewSummary.filmLid`

```python
filmLid: str | None = None
```

###### `lboxdlib.models.typedefs.ReviewSummary.filmName`

```python
filmName: str | None
```

###### `lboxdlib.models.typedefs.ReviewSummary.filmSlug`

```python
filmSlug: str | None
```

###### `lboxdlib.models.typedefs.ReviewSummary.filmUid`

```python
filmUid: str | None = None
```

###### `lboxdlib.models.typedefs.ReviewSummary.filmYear`

```python
filmYear: int | None = None
```

###### `lboxdlib.models.typedefs.ReviewSummary.from_dict`

```python
from_dict(data)
```

###### `lboxdlib.models.typedefs.ReviewSummary.fullTextUrl`

```python
fullTextUrl: str | None = None
```

###### `lboxdlib.models.typedefs.ReviewSummary.isFullReview`

```python
isFullReview: bool = False
```

###### `lboxdlib.models.typedefs.ReviewSummary.isNumberedReview`

```python
isNumberedReview: bool = False
```

###### `lboxdlib.models.typedefs.ReviewSummary.likedFilm`

```python
likedFilm: bool = False
```

###### `lboxdlib.models.typedefs.ReviewSummary.likesCount`

```python
likesCount: int | None = None
```

###### `lboxdlib.models.typedefs.ReviewSummary.likesUrl`

```python
likesUrl: str | None = None
```

###### `lboxdlib.models.typedefs.ReviewSummary.owner`

```python
owner: str | None
```

###### `lboxdlib.models.typedefs.ReviewSummary.ownerDisplayName`

```python
ownerDisplayName: str | None
```

###### `lboxdlib.models.typedefs.ReviewSummary.rating`

```python
rating: float | None = None
```

###### `lboxdlib.models.typedefs.ReviewSummary.ratingText`

```python
ratingText: str | None = None
```

###### `lboxdlib.models.typedefs.ReviewSummary.reviewCountForFilm`

```python
reviewCountForFilm: int | None = None
```

###### `lboxdlib.models.typedefs.ReviewSummary.reviewHtml`

```python
reviewHtml: str | None = None
```

###### `lboxdlib.models.typedefs.ReviewSummary.reviewLid`

```python
reviewLid: str | None = None
```

###### `lboxdlib.models.typedefs.ReviewSummary.reviewText`

```python
reviewText: str | None = None
```

###### `lboxdlib.models.typedefs.ReviewSummary.reviewUrl`

```python
reviewUrl: str | None = None
```

###### `lboxdlib.models.typedefs.ReviewSummary.reviewsUrl`

```python
reviewsUrl: str | None = None
```

###### `lboxdlib.models.typedefs.ReviewSummary.tagDetails`

```python
tagDetails: list[TagSummary] = field(default_factory=list)
```

###### `lboxdlib.models.typedefs.ReviewSummary.tags`

```python
tags: list[str] = field(default_factory=list)
```

###### `lboxdlib.models.typedefs.ReviewSummary.to_dict`

```python
to_dict()
```

###### `lboxdlib.models.typedefs.ReviewSummary.viewingAction`

```python
viewingAction: str | None = None
```

###### `lboxdlib.models.typedefs.ReviewSummary.viewingId`

```python
viewingId: int | None = None
```

###### `lboxdlib.models.typedefs.ReviewSummary.viewingUid`

```python
viewingUid: str | None = None
```

##### `lboxdlib.models.typedefs.SharePolicy`

```python
SharePolicy = Literal['You', 'Anyone', 'Friends']
```

##### `lboxdlib.models.typedefs.uid_from_poster`

```python
uid_from_poster(data)
```

Extract a Letterboxd film uid from a hydrated FilmSummary poster payload.

Hydrated list preview FilmSummary objects do not include uid directly, but
their poster URLs contain the numeric filmId segment.

#### `lboxdlib.models.uid_from_poster`

```python
uid_from_poster(data)
```

Extract a Letterboxd film uid from a hydrated FilmSummary poster payload.

Hydrated list preview FilmSummary objects do not include uid directly, but
their poster URLs contain the numeric filmId segment.

### `lboxdlib.parsers`

HTML parsers for Letterboxd pages and fragments.

**Modules:**

- [**activity**](#lboxdlib.parsers.activity) – Letterboxd activity-page extraction helpers.
- [**activity_summary**](#lboxdlib.parsers.activity_summary) – Serializable summary records for Letterboxd activity feeds.
- [**comments**](#lboxdlib.parsers.comments) – Parsers for Letterboxd review-comment HTML fragments.
- [**diary**](#lboxdlib.parsers.diary) – Parse diary-table HTML without fetching review pages or changing account state.
- [**films**](#lboxdlib.parsers.films) – 
- [**members**](#lboxdlib.parsers.members) – 
- [**reviews**](#lboxdlib.parsers.reviews) – 
- [**tags**](#lboxdlib.parsers.tags) – Parse tag links from review pages and search results.
- [**users**](#lboxdlib.parsers.users) – Letterboxd user/member extraction helpers.

**Classes:**

- [**ActivityActor**](#lboxdlib.parsers.ActivityActor) – 
- [**ActivitySummary**](#lboxdlib.parsers.ActivitySummary) – A JSON-safe report derived from one subject user's activity feed.
- [**ReferencedUser**](#lboxdlib.parsers.ReferencedUser) – 

**Functions:**

- [**extract_activity**](#lboxdlib.parsers.extract_activity) – Parse one Letterboxd activity page/fragment.
- [**extract_activity_items**](#lboxdlib.parsers.extract_activity_items) – 
- [**extract_comments**](#lboxdlib.parsers.extract_comments) – Parse a Letterboxd comment-list snapshot or delta fragment.
- [**extract_diary**](#lboxdlib.parsers.extract_diary) – Extract diary viewings in page order, preserving repeat viewings.
- [**extract_films**](#lboxdlib.parsers.extract_films) – Extract incomplete FilmSummary records from visible LazyPosters.
- [**extract_lids**](#lboxdlib.parsers.extract_lids) – 
- [**extract_member_summaries**](#lboxdlib.parsers.extract_member_summaries) – Extract all basic MemberSummary records from a Letterboxd page/fragment
- [**extract_reviews**](#lboxdlib.parsers.extract_reviews) – Extract ReviewSummary objects from a Letterboxd reviews page.
- [**extract_tags**](#lboxdlib.parsers.extract_tags) – Extract tags from a full review page or Letterboxd search results.
- [**extract_user_slugs**](#lboxdlib.parsers.extract_user_slugs) – Return unique member slugs from a Letterboxd page/fragment.
- [**extract_users**](#lboxdlib.parsers.extract_users) – Extract UserSummary objects from a Letterboxd HTML page/fragment.
- [**member_summary_from_dom**](#lboxdlib.parsers.member_summary_from_dom) – Parse one Letterboxd <div class="person-summary"> block into a basic
- [**slugs_for_pronouns**](#lboxdlib.parsers.slugs_for_pronouns) – Return slugs for users whose established pronouns include ``pronouns``.

#### `lboxdlib.parsers.ActivityActor`

```python
ActivityActor(slug, displayName, url=None, avatarUrl=None, pronouns=None, gender=None)
```

**Attributes:**

- [**avatarUrl**](#lboxdlib.parsers.ActivityActor.avatarUrl) (<code>[str](#str) | None</code>) – 
- [**displayName**](#lboxdlib.parsers.ActivityActor.displayName) (<code>[str](#str) | None</code>) – 
- [**gender**](#lboxdlib.parsers.ActivityActor.gender) (<code>[str](#str) | None</code>) – 
- [**pronouns**](#lboxdlib.parsers.ActivityActor.pronouns) (<code>[str](#str) | None</code>) – 
- [**slug**](#lboxdlib.parsers.ActivityActor.slug) (<code>[str](#str) | None</code>) – 
- [**url**](#lboxdlib.parsers.ActivityActor.url) (<code>[str](#str) | None</code>) – 

##### `lboxdlib.parsers.ActivityActor.avatarUrl`

```python
avatarUrl: str | None = None
```

##### `lboxdlib.parsers.ActivityActor.displayName`

```python
displayName: str | None
```

##### `lboxdlib.parsers.ActivityActor.gender`

```python
gender: str | None = None
```

##### `lboxdlib.parsers.ActivityActor.pronouns`

```python
pronouns: str | None = None
```

##### `lboxdlib.parsers.ActivityActor.slug`

```python
slug: str | None
```

##### `lboxdlib.parsers.ActivityActor.url`

```python
url: str | None = None
```

#### `lboxdlib.parsers.ActivitySummary`

```python
ActivitySummary(subjectSlug, subjectDisplayName, likedReviewsCount, likedListsCount, followedUsersCount, referencedUsers, commentTexts, reviewTexts, assignedRatings, otherFilms, subjectPronouns=None, subjectGender=None)
```

A JSON-safe report derived from one subject user's activity feed.

**Functions:**

- [**format_for_human**](#lboxdlib.parsers.ActivitySummary.format_for_human) – Return a readable plain-text rendering of the summary.
- [**from_activities**](#lboxdlib.parsers.ActivitySummary.from_activities) – Build a summary from activity objects or activity dictionaries.

**Attributes:**

- [**assignedRatings**](#lboxdlib.parsers.ActivitySummary.assignedRatings) (<code>[list](#list)[[AssignedRating](#lboxdlib.parsers.activity_summary.AssignedRating)]</code>) – 
- [**commentTexts**](#lboxdlib.parsers.ActivitySummary.commentTexts) (<code>[list](#list)[[str](#str)]</code>) – 
- [**followedUsersCount**](#lboxdlib.parsers.ActivitySummary.followedUsersCount) (<code>[int](#int)</code>) – 
- [**likedListsCount**](#lboxdlib.parsers.ActivitySummary.likedListsCount) (<code>[int](#int)</code>) – 
- [**likedReviewsCount**](#lboxdlib.parsers.ActivitySummary.likedReviewsCount) (<code>[int](#int)</code>) – 
- [**otherFilms**](#lboxdlib.parsers.ActivitySummary.otherFilms) (<code>[list](#list)[[ReferencedFilm](#lboxdlib.parsers.activity_summary.ReferencedFilm)]</code>) – 
- [**referencedUsers**](#lboxdlib.parsers.ActivitySummary.referencedUsers) (<code>[list](#list)[[ReferencedUser](#lboxdlib.parsers.activity_summary.ReferencedUser)]</code>) – 
- [**reviewTexts**](#lboxdlib.parsers.ActivitySummary.reviewTexts) (<code>[list](#list)[[str](#str)]</code>) – 
- [**subjectDisplayName**](#lboxdlib.parsers.ActivitySummary.subjectDisplayName) (<code>[str](#str) | None</code>) – 
- [**subjectGender**](#lboxdlib.parsers.ActivitySummary.subjectGender) (<code>[str](#str) | None</code>) – 
- [**subjectPronouns**](#lboxdlib.parsers.ActivitySummary.subjectPronouns) (<code>[str](#str) | None</code>) – 
- [**subjectSlug**](#lboxdlib.parsers.ActivitySummary.subjectSlug) (<code>[str](#str) | None</code>) – 

##### `lboxdlib.parsers.ActivitySummary.assignedRatings`

```python
assignedRatings: list[AssignedRating]
```

##### `lboxdlib.parsers.ActivitySummary.commentTexts`

```python
commentTexts: list[str]
```

##### `lboxdlib.parsers.ActivitySummary.followedUsersCount`

```python
followedUsersCount: int
```

##### `lboxdlib.parsers.ActivitySummary.format_for_human`

```python
format_for_human()
```

Return a readable plain-text rendering of the summary.

##### `lboxdlib.parsers.ActivitySummary.from_activities`

```python
from_activities(activities, *, subject_slug=None)
```

Build a summary from activity objects or activity dictionaries.

``subject_slug`` is optional for a normal single-user activity feed. If
omitted, the subject is inferred from the most frequent ``actor.slug``;
feeds without actors fall back to the most frequent ``ownerSlug``.

Duplicate non-null activity IDs are counted only once. Text and rating
lists preserve feed order. Referenced users and other films are unique
by slug and preserve their first appearance.

##### `lboxdlib.parsers.ActivitySummary.likedListsCount`

```python
likedListsCount: int
```

##### `lboxdlib.parsers.ActivitySummary.likedReviewsCount`

```python
likedReviewsCount: int
```

##### `lboxdlib.parsers.ActivitySummary.otherFilms`

```python
otherFilms: list[ReferencedFilm]
```

##### `lboxdlib.parsers.ActivitySummary.referencedUsers`

```python
referencedUsers: list[ReferencedUser]
```

##### `lboxdlib.parsers.ActivitySummary.reviewTexts`

```python
reviewTexts: list[str]
```

##### `lboxdlib.parsers.ActivitySummary.subjectDisplayName`

```python
subjectDisplayName: str | None
```

##### `lboxdlib.parsers.ActivitySummary.subjectGender`

```python
subjectGender: str | None = None
```

##### `lboxdlib.parsers.ActivitySummary.subjectPronouns`

```python
subjectPronouns: str | None = None
```

##### `lboxdlib.parsers.ActivitySummary.subjectSlug`

```python
subjectSlug: str | None
```

#### `lboxdlib.parsers.ReferencedUser`

```python
ReferencedUser(slug, displayName, gender=None, pronouns=None)
```

**Attributes:**

- [**displayName**](#lboxdlib.parsers.ReferencedUser.displayName) (<code>[str](#str) | None</code>) – 
- [**gender**](#lboxdlib.parsers.ReferencedUser.gender) (<code>[str](#str) | None</code>) – 
- [**pronouns**](#lboxdlib.parsers.ReferencedUser.pronouns) (<code>[str](#str) | None</code>) – 
- [**slug**](#lboxdlib.parsers.ReferencedUser.slug) (<code>[str](#str)</code>) – 

##### `lboxdlib.parsers.ReferencedUser.displayName`

```python
displayName: str | None
```

##### `lboxdlib.parsers.ReferencedUser.gender`

```python
gender: str | None = None
```

##### `lboxdlib.parsers.ReferencedUser.pronouns`

```python
pronouns: str | None = None
```

##### `lboxdlib.parsers.ReferencedUser.slug`

```python
slug: str
```

#### `lboxdlib.parsers.activity`

Letterboxd activity-page extraction helpers.

This module parses the activity DOM that Letterboxd returns from activity pages
and activity pagination fragments. It deliberately separates full embedded
review rows from compact rows that merely reference a review.

<details class="public-entry-points" open markdown="1">
<summary>Public entry points</summary>

extract_activity(html_doc, *, session, ...)
    Parse one activity page/fragment. If hydrate_likes=True, full embedded
    ReviewActivity rows are hydrated through /ajax/letterboxd-metadata/.

fetch_activities(session, url, start=1, pages=20, verbose=False, ...)
    Fetch activity pages through the specialized activity AJAX paginator,
    parse each fragment, then hydrate all ReviewActivity liked states in one pass.

</details>

<details class="core-boundary" open markdown="1">
<summary>Core boundary</summary>

ReviewActivity is an embedded review/viewing object:
    section.activity-row[data-activity-id]
    + article.production-viewing
    + LazyPoster film object
    + review LikeComponent / viewing uid

ReviewReferenceActivity is a compact feed event about a review:
    "X liked Y's review of Film"
    "X commented on Y's review of Film"

</details>

Only ReviewActivity has likedReviewByMe. Compact review references do not have
review LikeComponent data, so they cannot directly hydrate review liked state.

**Classes:**

- [**ActivityActor**](#lboxdlib.parsers.activity.ActivityActor) – 
- [**ActivityBase**](#lboxdlib.parsers.activity.ActivityBase) – 
- [**ActivityHydrationError**](#lboxdlib.parsers.activity.ActivityHydrationError) – Raised when review liked-state hydration fails or is incomplete.
- [**ActivityKind**](#lboxdlib.parsers.activity.ActivityKind) – 
- [**ActivityParseError**](#lboxdlib.parsers.activity.ActivityParseError) – Raised when a row cannot be parsed according to the declared DOM contract.
- [**BasicActivity**](#lboxdlib.parsers.activity.BasicActivity) – 
- [**DiaryActivity**](#lboxdlib.parsers.activity.DiaryActivity) – Basic activity row for a diary/rated viewing without an embedded review.
- [**FilmRef**](#lboxdlib.parsers.activity.FilmRef) – 
- [**FollowActivity**](#lboxdlib.parsers.activity.FollowActivity) – 
- [**ListActivity**](#lboxdlib.parsers.activity.ListActivity) – 
- [**MetadataHydrationResult**](#lboxdlib.parsers.activity.MetadataHydrationResult) – 
- [**ReviewActivity**](#lboxdlib.parsers.activity.ReviewActivity) – 
- [**ReviewReferenceActivity**](#lboxdlib.parsers.activity.ReviewReferenceActivity) – Compact row that references a review but does not embed the review object.
- [**UnknownActivity**](#lboxdlib.parsers.activity.UnknownActivity) – 
- [**WatchlistActivity**](#lboxdlib.parsers.activity.WatchlistActivity) – 

**Functions:**

- [**activity_from_row**](#lboxdlib.parsers.activity.activity_from_row) – 
- [**as_dicts**](#lboxdlib.parsers.activity.as_dicts) – 
- [**extract_activity**](#lboxdlib.parsers.activity.extract_activity) – Parse one Letterboxd activity page/fragment.
- [**extract_activity_items**](#lboxdlib.parsers.activity.extract_activity_items) – 
- [**hydrate_review_likes**](#lboxdlib.parsers.activity.hydrate_review_likes) – Hydrate likedReviewByMe for full ReviewActivity items.
- [**iter_activity_rows**](#lboxdlib.parsers.activity.iter_activity_rows) – 
- [**iter_activity_rows_from_soup**](#lboxdlib.parsers.activity.iter_activity_rows_from_soup) – Return real activity rows only.

**Attributes:**

- [**ActivityItem**](#lboxdlib.parsers.activity.ActivityItem) (<code>[TypeAlias](#typing.TypeAlias)</code>) – 
- [**BASE_URL**](#lboxdlib.parsers.activity.BASE_URL) – 
- [**METADATA_ENDPOINT**](#lboxdlib.parsers.activity.METADATA_ENDPOINT) – 
- [**MODULE_VERSION**](#lboxdlib.parsers.activity.MODULE_VERSION) – 

##### `lboxdlib.parsers.activity.ActivityActor`

```python
ActivityActor(slug, displayName, url=None, avatarUrl=None, pronouns=None, gender=None)
```

**Attributes:**

- [**avatarUrl**](#lboxdlib.parsers.activity.ActivityActor.avatarUrl) (<code>[str](#str) | None</code>) – 
- [**displayName**](#lboxdlib.parsers.activity.ActivityActor.displayName) (<code>[str](#str) | None</code>) – 
- [**gender**](#lboxdlib.parsers.activity.ActivityActor.gender) (<code>[str](#str) | None</code>) – 
- [**pronouns**](#lboxdlib.parsers.activity.ActivityActor.pronouns) (<code>[str](#str) | None</code>) – 
- [**slug**](#lboxdlib.parsers.activity.ActivityActor.slug) (<code>[str](#str) | None</code>) – 
- [**url**](#lboxdlib.parsers.activity.ActivityActor.url) (<code>[str](#str) | None</code>) – 

###### `lboxdlib.parsers.activity.ActivityActor.avatarUrl`

```python
avatarUrl: str | None = None
```

###### `lboxdlib.parsers.activity.ActivityActor.displayName`

```python
displayName: str | None
```

###### `lboxdlib.parsers.activity.ActivityActor.gender`

```python
gender: str | None = None
```

###### `lboxdlib.parsers.activity.ActivityActor.pronouns`

```python
pronouns: str | None = None
```

###### `lboxdlib.parsers.activity.ActivityActor.slug`

```python
slug: str | None
```

###### `lboxdlib.parsers.activity.ActivityActor.url`

```python
url: str | None = None
```

##### `lboxdlib.parsers.activity.ActivityBase`

```python
ActivityBase(kind, activityId, actor, datetime, rowClasses=tuple(), rawText=None, rawHtml=None)
```

**Attributes:**

- [**activityId**](#lboxdlib.parsers.activity.ActivityBase.activityId) (<code>[str](#str) | None</code>) – 
- [**actor**](#lboxdlib.parsers.activity.ActivityBase.actor) (<code>[ActivityActor](#lboxdlib.parsers.activity.ActivityActor) | None</code>) – 
- [**datetime**](#lboxdlib.parsers.activity.ActivityBase.datetime) (<code>[str](#str) | None</code>) – 
- [**kind**](#lboxdlib.parsers.activity.ActivityBase.kind) (<code>[ActivityKind](#lboxdlib.parsers.activity.ActivityKind)</code>) – 
- [**rawHtml**](#lboxdlib.parsers.activity.ActivityBase.rawHtml) (<code>[str](#str) | None</code>) – 
- [**rawText**](#lboxdlib.parsers.activity.ActivityBase.rawText) (<code>[str](#str) | None</code>) – 
- [**rowClasses**](#lboxdlib.parsers.activity.ActivityBase.rowClasses) (<code>[tuple](#tuple)[[str](#str), ...]</code>) – 

###### `lboxdlib.parsers.activity.ActivityBase.activityId`

```python
activityId: str | None
```

###### `lboxdlib.parsers.activity.ActivityBase.actor`

```python
actor: ActivityActor | None
```

###### `lboxdlib.parsers.activity.ActivityBase.datetime`

```python
datetime: str | None
```

###### `lboxdlib.parsers.activity.ActivityBase.kind`

```python
kind: ActivityKind
```

###### `lboxdlib.parsers.activity.ActivityBase.rawHtml`

```python
rawHtml: str | None = None
```

###### `lboxdlib.parsers.activity.ActivityBase.rawText`

```python
rawText: str | None = None
```

###### `lboxdlib.parsers.activity.ActivityBase.rowClasses`

```python
rowClasses: tuple[str, ...] = field(default_factory=tuple)
```

##### `lboxdlib.parsers.activity.ActivityHydrationError`

Bases: <code>[RuntimeError](#RuntimeError)</code>

Raised when review liked-state hydration fails or is incomplete.

##### `lboxdlib.parsers.activity.ActivityItem`

```python
ActivityItem: TypeAlias = ReviewActivity | ReviewReferenceActivity | DiaryActivity | WatchlistActivity | ListActivity | FollowActivity | BasicActivity | UnknownActivity
```

##### `lboxdlib.parsers.activity.ActivityKind`

Bases: <code>[str](#str)</code>, <code>[Enum](#enum.Enum)</code>

**Attributes:**

- [**BASIC**](#lboxdlib.parsers.activity.ActivityKind.BASIC) – 
- [**DIARY**](#lboxdlib.parsers.activity.ActivityKind.DIARY) – 
- [**FOLLOW**](#lboxdlib.parsers.activity.ActivityKind.FOLLOW) – 
- [**LIST**](#lboxdlib.parsers.activity.ActivityKind.LIST) – 
- [**REVIEW**](#lboxdlib.parsers.activity.ActivityKind.REVIEW) – 
- [**REVIEW_REFERENCE**](#lboxdlib.parsers.activity.ActivityKind.REVIEW_REFERENCE) – 
- [**UNKNOWN**](#lboxdlib.parsers.activity.ActivityKind.UNKNOWN) – 
- [**WATCHLIST**](#lboxdlib.parsers.activity.ActivityKind.WATCHLIST) – 

###### `lboxdlib.parsers.activity.ActivityKind.BASIC`

```python
BASIC = 'basic'
```

###### `lboxdlib.parsers.activity.ActivityKind.DIARY`

```python
DIARY = 'diary'
```

###### `lboxdlib.parsers.activity.ActivityKind.FOLLOW`

```python
FOLLOW = 'follow'
```

###### `lboxdlib.parsers.activity.ActivityKind.LIST`

```python
LIST = 'list'
```

###### `lboxdlib.parsers.activity.ActivityKind.REVIEW`

```python
REVIEW = 'review'
```

###### `lboxdlib.parsers.activity.ActivityKind.REVIEW_REFERENCE`

```python
REVIEW_REFERENCE = 'review_reference'
```

###### `lboxdlib.parsers.activity.ActivityKind.UNKNOWN`

```python
UNKNOWN = 'unknown'
```

###### `lboxdlib.parsers.activity.ActivityKind.WATCHLIST`

```python
WATCHLIST = 'watchlist'
```

##### `lboxdlib.parsers.activity.ActivityParseError`

Bases: <code>[RuntimeError](#RuntimeError)</code>

Raised when a row cannot be parsed according to the declared DOM contract.

##### `lboxdlib.parsers.activity.BASE_URL`

```python
BASE_URL = 'https://letterboxd.com'
```

##### `lboxdlib.parsers.activity.BasicActivity`

```python
BasicActivity(kind, activityId, actor, datetime, rowClasses=tuple(), rawText=None, rawHtml=None, action=None, targetUrl=None, targetText=None, reason=None)
```

Bases: <code>[ActivityBase](#lboxdlib.parsers.activity.ActivityBase)</code>

**Attributes:**

- [**action**](#lboxdlib.parsers.activity.BasicActivity.action) (<code>[str](#str) | None</code>) – 
- [**activityId**](#lboxdlib.parsers.activity.BasicActivity.activityId) (<code>[str](#str) | None</code>) – 
- [**actor**](#lboxdlib.parsers.activity.BasicActivity.actor) (<code>[ActivityActor](#lboxdlib.parsers.activity.ActivityActor) | None</code>) – 
- [**datetime**](#lboxdlib.parsers.activity.BasicActivity.datetime) (<code>[str](#str) | None</code>) – 
- [**kind**](#lboxdlib.parsers.activity.BasicActivity.kind) (<code>[ActivityKind](#lboxdlib.parsers.activity.ActivityKind)</code>) – 
- [**rawHtml**](#lboxdlib.parsers.activity.BasicActivity.rawHtml) (<code>[str](#str) | None</code>) – 
- [**rawText**](#lboxdlib.parsers.activity.BasicActivity.rawText) (<code>[str](#str) | None</code>) – 
- [**reason**](#lboxdlib.parsers.activity.BasicActivity.reason) (<code>[str](#str) | None</code>) – 
- [**rowClasses**](#lboxdlib.parsers.activity.BasicActivity.rowClasses) (<code>[tuple](#tuple)[[str](#str), ...]</code>) – 
- [**targetText**](#lboxdlib.parsers.activity.BasicActivity.targetText) (<code>[str](#str) | None</code>) – 
- [**targetUrl**](#lboxdlib.parsers.activity.BasicActivity.targetUrl) (<code>[str](#str) | None</code>) – 

###### `lboxdlib.parsers.activity.BasicActivity.action`

```python
action: str | None = None
```

###### `lboxdlib.parsers.activity.BasicActivity.activityId`

```python
activityId: str | None
```

###### `lboxdlib.parsers.activity.BasicActivity.actor`

```python
actor: ActivityActor | None
```

###### `lboxdlib.parsers.activity.BasicActivity.datetime`

```python
datetime: str | None
```

###### `lboxdlib.parsers.activity.BasicActivity.kind`

```python
kind: ActivityKind
```

###### `lboxdlib.parsers.activity.BasicActivity.rawHtml`

```python
rawHtml: str | None = None
```

###### `lboxdlib.parsers.activity.BasicActivity.rawText`

```python
rawText: str | None = None
```

###### `lboxdlib.parsers.activity.BasicActivity.reason`

```python
reason: str | None = None
```

###### `lboxdlib.parsers.activity.BasicActivity.rowClasses`

```python
rowClasses: tuple[str, ...] = field(default_factory=tuple)
```

###### `lboxdlib.parsers.activity.BasicActivity.targetText`

```python
targetText: str | None = None
```

###### `lboxdlib.parsers.activity.BasicActivity.targetUrl`

```python
targetUrl: str | None = None
```

##### `lboxdlib.parsers.activity.DiaryActivity`

```python
DiaryActivity(kind, activityId, actor, datetime, rowClasses=tuple(), rawText=None, rawHtml=None, ownerSlug=None, ownerDisplayName=None, film=None, targetUrl=None, rating=None, ratingText=None, viewingAction=None, likedFilm=None, diaryDateText=None)
```

Bases: <code>[ActivityBase](#lboxdlib.parsers.activity.ActivityBase)</code>

Basic activity row for a diary/rated viewing without an embedded review.

**Attributes:**

- [**activityId**](#lboxdlib.parsers.activity.DiaryActivity.activityId) (<code>[str](#str) | None</code>) – 
- [**actor**](#lboxdlib.parsers.activity.DiaryActivity.actor) (<code>[ActivityActor](#lboxdlib.parsers.activity.ActivityActor) | None</code>) – 
- [**datetime**](#lboxdlib.parsers.activity.DiaryActivity.datetime) (<code>[str](#str) | None</code>) – 
- [**diaryDateText**](#lboxdlib.parsers.activity.DiaryActivity.diaryDateText) (<code>[str](#str) | None</code>) – 
- [**film**](#lboxdlib.parsers.activity.DiaryActivity.film) (<code>[FilmRef](#lboxdlib.parsers.activity.FilmRef) | None</code>) – 
- [**kind**](#lboxdlib.parsers.activity.DiaryActivity.kind) (<code>[ActivityKind](#lboxdlib.parsers.activity.ActivityKind)</code>) – 
- [**likedFilm**](#lboxdlib.parsers.activity.DiaryActivity.likedFilm) (<code>[bool](#bool) | None</code>) – 
- [**ownerDisplayName**](#lboxdlib.parsers.activity.DiaryActivity.ownerDisplayName) (<code>[str](#str) | None</code>) – 
- [**ownerSlug**](#lboxdlib.parsers.activity.DiaryActivity.ownerSlug) (<code>[str](#str) | None</code>) – 
- [**rating**](#lboxdlib.parsers.activity.DiaryActivity.rating) (<code>[float](#float) | None</code>) – 
- [**ratingText**](#lboxdlib.parsers.activity.DiaryActivity.ratingText) (<code>[str](#str) | None</code>) – 
- [**rawHtml**](#lboxdlib.parsers.activity.DiaryActivity.rawHtml) (<code>[str](#str) | None</code>) – 
- [**rawText**](#lboxdlib.parsers.activity.DiaryActivity.rawText) (<code>[str](#str) | None</code>) – 
- [**rowClasses**](#lboxdlib.parsers.activity.DiaryActivity.rowClasses) (<code>[tuple](#tuple)[[str](#str), ...]</code>) – 
- [**targetUrl**](#lboxdlib.parsers.activity.DiaryActivity.targetUrl) (<code>[str](#str) | None</code>) – 
- [**viewingAction**](#lboxdlib.parsers.activity.DiaryActivity.viewingAction) (<code>[str](#str) | None</code>) – 

###### `lboxdlib.parsers.activity.DiaryActivity.activityId`

```python
activityId: str | None
```

###### `lboxdlib.parsers.activity.DiaryActivity.actor`

```python
actor: ActivityActor | None
```

###### `lboxdlib.parsers.activity.DiaryActivity.datetime`

```python
datetime: str | None
```

###### `lboxdlib.parsers.activity.DiaryActivity.diaryDateText`

```python
diaryDateText: str | None = None
```

###### `lboxdlib.parsers.activity.DiaryActivity.film`

```python
film: FilmRef | None = None
```

###### `lboxdlib.parsers.activity.DiaryActivity.kind`

```python
kind: ActivityKind
```

###### `lboxdlib.parsers.activity.DiaryActivity.likedFilm`

```python
likedFilm: bool | None = None
```

###### `lboxdlib.parsers.activity.DiaryActivity.ownerDisplayName`

```python
ownerDisplayName: str | None = None
```

###### `lboxdlib.parsers.activity.DiaryActivity.ownerSlug`

```python
ownerSlug: str | None = None
```

###### `lboxdlib.parsers.activity.DiaryActivity.rating`

```python
rating: float | None = None
```

###### `lboxdlib.parsers.activity.DiaryActivity.ratingText`

```python
ratingText: str | None = None
```

###### `lboxdlib.parsers.activity.DiaryActivity.rawHtml`

```python
rawHtml: str | None = None
```

###### `lboxdlib.parsers.activity.DiaryActivity.rawText`

```python
rawText: str | None = None
```

###### `lboxdlib.parsers.activity.DiaryActivity.rowClasses`

```python
rowClasses: tuple[str, ...] = field(default_factory=tuple)
```

###### `lboxdlib.parsers.activity.DiaryActivity.targetUrl`

```python
targetUrl: str | None = None
```

###### `lboxdlib.parsers.activity.DiaryActivity.viewingAction`

```python
viewingAction: str | None = None
```

##### `lboxdlib.parsers.activity.FilmRef`

```python
FilmRef(slug, name, year=None, lid=None, uid=None, url=None)
```

**Attributes:**

- [**lid**](#lboxdlib.parsers.activity.FilmRef.lid) (<code>[str](#str) | None</code>) – 
- [**name**](#lboxdlib.parsers.activity.FilmRef.name) (<code>[str](#str) | None</code>) – 
- [**slug**](#lboxdlib.parsers.activity.FilmRef.slug) (<code>[str](#str) | None</code>) – 
- [**uid**](#lboxdlib.parsers.activity.FilmRef.uid) (<code>[str](#str) | None</code>) – 
- [**url**](#lboxdlib.parsers.activity.FilmRef.url) (<code>[str](#str) | None</code>) – 
- [**year**](#lboxdlib.parsers.activity.FilmRef.year) (<code>[int](#int) | None</code>) – 

###### `lboxdlib.parsers.activity.FilmRef.lid`

```python
lid: str | None = None
```

###### `lboxdlib.parsers.activity.FilmRef.name`

```python
name: str | None
```

###### `lboxdlib.parsers.activity.FilmRef.slug`

```python
slug: str | None
```

###### `lboxdlib.parsers.activity.FilmRef.uid`

```python
uid: str | None = None
```

###### `lboxdlib.parsers.activity.FilmRef.url`

```python
url: str | None = None
```

###### `lboxdlib.parsers.activity.FilmRef.year`

```python
year: int | None = None
```

##### `lboxdlib.parsers.activity.FollowActivity`

```python
FollowActivity(kind, activityId, actor, datetime, rowClasses=tuple(), rawText=None, rawHtml=None, action=None, targetSlug=None, targetDisplayName=None, targetUrl=None)
```

Bases: <code>[ActivityBase](#lboxdlib.parsers.activity.ActivityBase)</code>

**Attributes:**

- [**action**](#lboxdlib.parsers.activity.FollowActivity.action) (<code>[str](#str) | None</code>) – 
- [**activityId**](#lboxdlib.parsers.activity.FollowActivity.activityId) (<code>[str](#str) | None</code>) – 
- [**actor**](#lboxdlib.parsers.activity.FollowActivity.actor) (<code>[ActivityActor](#lboxdlib.parsers.activity.ActivityActor) | None</code>) – 
- [**datetime**](#lboxdlib.parsers.activity.FollowActivity.datetime) (<code>[str](#str) | None</code>) – 
- [**kind**](#lboxdlib.parsers.activity.FollowActivity.kind) (<code>[ActivityKind](#lboxdlib.parsers.activity.ActivityKind)</code>) – 
- [**rawHtml**](#lboxdlib.parsers.activity.FollowActivity.rawHtml) (<code>[str](#str) | None</code>) – 
- [**rawText**](#lboxdlib.parsers.activity.FollowActivity.rawText) (<code>[str](#str) | None</code>) – 
- [**rowClasses**](#lboxdlib.parsers.activity.FollowActivity.rowClasses) (<code>[tuple](#tuple)[[str](#str), ...]</code>) – 
- [**targetDisplayName**](#lboxdlib.parsers.activity.FollowActivity.targetDisplayName) (<code>[str](#str) | None</code>) – 
- [**targetSlug**](#lboxdlib.parsers.activity.FollowActivity.targetSlug) (<code>[str](#str) | None</code>) – 
- [**targetUrl**](#lboxdlib.parsers.activity.FollowActivity.targetUrl) (<code>[str](#str) | None</code>) – 

###### `lboxdlib.parsers.activity.FollowActivity.action`

```python
action: str | None = None
```

###### `lboxdlib.parsers.activity.FollowActivity.activityId`

```python
activityId: str | None
```

###### `lboxdlib.parsers.activity.FollowActivity.actor`

```python
actor: ActivityActor | None
```

###### `lboxdlib.parsers.activity.FollowActivity.datetime`

```python
datetime: str | None
```

###### `lboxdlib.parsers.activity.FollowActivity.kind`

```python
kind: ActivityKind
```

###### `lboxdlib.parsers.activity.FollowActivity.rawHtml`

```python
rawHtml: str | None = None
```

###### `lboxdlib.parsers.activity.FollowActivity.rawText`

```python
rawText: str | None = None
```

###### `lboxdlib.parsers.activity.FollowActivity.rowClasses`

```python
rowClasses: tuple[str, ...] = field(default_factory=tuple)
```

###### `lboxdlib.parsers.activity.FollowActivity.targetDisplayName`

```python
targetDisplayName: str | None = None
```

###### `lboxdlib.parsers.activity.FollowActivity.targetSlug`

```python
targetSlug: str | None = None
```

###### `lboxdlib.parsers.activity.FollowActivity.targetUrl`

```python
targetUrl: str | None = None
```

##### `lboxdlib.parsers.activity.ListActivity`

```python
ListActivity(kind, activityId, actor, datetime, rowClasses=tuple(), rawText=None, rawHtml=None, action=None, listOwnerSlug=None, listSlug=None, listName=None, listUrl=None)
```

Bases: <code>[ActivityBase](#lboxdlib.parsers.activity.ActivityBase)</code>

**Attributes:**

- [**action**](#lboxdlib.parsers.activity.ListActivity.action) (<code>[str](#str) | None</code>) – 
- [**activityId**](#lboxdlib.parsers.activity.ListActivity.activityId) (<code>[str](#str) | None</code>) – 
- [**actor**](#lboxdlib.parsers.activity.ListActivity.actor) (<code>[ActivityActor](#lboxdlib.parsers.activity.ActivityActor) | None</code>) – 
- [**datetime**](#lboxdlib.parsers.activity.ListActivity.datetime) (<code>[str](#str) | None</code>) – 
- [**kind**](#lboxdlib.parsers.activity.ListActivity.kind) (<code>[ActivityKind](#lboxdlib.parsers.activity.ActivityKind)</code>) – 
- [**listName**](#lboxdlib.parsers.activity.ListActivity.listName) (<code>[str](#str) | None</code>) – 
- [**listOwnerSlug**](#lboxdlib.parsers.activity.ListActivity.listOwnerSlug) (<code>[str](#str) | None</code>) – 
- [**listSlug**](#lboxdlib.parsers.activity.ListActivity.listSlug) (<code>[str](#str) | None</code>) – 
- [**listUrl**](#lboxdlib.parsers.activity.ListActivity.listUrl) (<code>[str](#str) | None</code>) – 
- [**rawHtml**](#lboxdlib.parsers.activity.ListActivity.rawHtml) (<code>[str](#str) | None</code>) – 
- [**rawText**](#lboxdlib.parsers.activity.ListActivity.rawText) (<code>[str](#str) | None</code>) – 
- [**rowClasses**](#lboxdlib.parsers.activity.ListActivity.rowClasses) (<code>[tuple](#tuple)[[str](#str), ...]</code>) – 

###### `lboxdlib.parsers.activity.ListActivity.action`

```python
action: str | None = None
```

###### `lboxdlib.parsers.activity.ListActivity.activityId`

```python
activityId: str | None
```

###### `lboxdlib.parsers.activity.ListActivity.actor`

```python
actor: ActivityActor | None
```

###### `lboxdlib.parsers.activity.ListActivity.datetime`

```python
datetime: str | None
```

###### `lboxdlib.parsers.activity.ListActivity.kind`

```python
kind: ActivityKind
```

###### `lboxdlib.parsers.activity.ListActivity.listName`

```python
listName: str | None = None
```

###### `lboxdlib.parsers.activity.ListActivity.listOwnerSlug`

```python
listOwnerSlug: str | None = None
```

###### `lboxdlib.parsers.activity.ListActivity.listSlug`

```python
listSlug: str | None = None
```

###### `lboxdlib.parsers.activity.ListActivity.listUrl`

```python
listUrl: str | None = None
```

###### `lboxdlib.parsers.activity.ListActivity.rawHtml`

```python
rawHtml: str | None = None
```

###### `lboxdlib.parsers.activity.ListActivity.rawText`

```python
rawText: str | None = None
```

###### `lboxdlib.parsers.activity.ListActivity.rowClasses`

```python
rowClasses: tuple[str, ...] = field(default_factory=tuple)
```

##### `lboxdlib.parsers.activity.METADATA_ENDPOINT`

```python
METADATA_ENDPOINT = f'{BASE_URL}/ajax/letterboxd-metadata/'
```

##### `lboxdlib.parsers.activity.MODULE_VERSION`

```python
MODULE_VERSION = 'activity_from_page_incoming_v5_20260804'
```

##### `lboxdlib.parsers.activity.MetadataHydrationResult`

```python
MetadataHydrationResult(requestedLikeables, likedLikeables, requestedProductions, csrf=None, raw=None)
```

**Attributes:**

- [**csrf**](#lboxdlib.parsers.activity.MetadataHydrationResult.csrf) (<code>[str](#str) | None</code>) – 
- [**likedLikeables**](#lboxdlib.parsers.activity.MetadataHydrationResult.likedLikeables) (<code>[set](#set)[[str](#str)]</code>) – 
- [**raw**](#lboxdlib.parsers.activity.MetadataHydrationResult.raw) (<code>[dict](#dict)[[str](#str), [Any](#typing.Any)] | None</code>) – 
- [**requestedLikeables**](#lboxdlib.parsers.activity.MetadataHydrationResult.requestedLikeables) (<code>[set](#set)[[str](#str)]</code>) – 
- [**requestedProductions**](#lboxdlib.parsers.activity.MetadataHydrationResult.requestedProductions) (<code>[set](#set)[[str](#str)]</code>) – 

###### `lboxdlib.parsers.activity.MetadataHydrationResult.csrf`

```python
csrf: str | None = None
```

###### `lboxdlib.parsers.activity.MetadataHydrationResult.likedLikeables`

```python
likedLikeables: set[str]
```

###### `lboxdlib.parsers.activity.MetadataHydrationResult.raw`

```python
raw: dict[str, Any] | None = None
```

###### `lboxdlib.parsers.activity.MetadataHydrationResult.requestedLikeables`

```python
requestedLikeables: set[str]
```

###### `lboxdlib.parsers.activity.MetadataHydrationResult.requestedProductions`

```python
requestedProductions: set[str]
```

##### `lboxdlib.parsers.activity.ReviewActivity`

```python
ReviewActivity(kind, activityId, actor, datetime, rowClasses=tuple(), rawText=None, rawHtml=None, ownerSlug=None, ownerDisplayName=None, film=None, reviewUrl=None, reviewLid=None, viewingUid=None, viewingId=None, rating=None, ratingText=None, viewingAction=None, reviewText=None, reviewHtml=None, fullTextUrl=None, likedFilm=None, likedReviewByMe=None, needsHydrationForLikeState=True, likesCount=None, likesUrl=None, commentsCount=None, commentsUrl=None, tags=list())
```

Bases: <code>[ActivityBase](#lboxdlib.parsers.activity.ActivityBase)</code>

**Attributes:**

- [**activityId**](#lboxdlib.parsers.activity.ReviewActivity.activityId) (<code>[str](#str) | None</code>) – 
- [**actor**](#lboxdlib.parsers.activity.ReviewActivity.actor) (<code>[ActivityActor](#lboxdlib.parsers.activity.ActivityActor) | None</code>) – 
- [**commentsCount**](#lboxdlib.parsers.activity.ReviewActivity.commentsCount) (<code>[int](#int) | None</code>) – 
- [**commentsUrl**](#lboxdlib.parsers.activity.ReviewActivity.commentsUrl) (<code>[str](#str) | None</code>) – 
- [**datetime**](#lboxdlib.parsers.activity.ReviewActivity.datetime) (<code>[str](#str) | None</code>) – 
- [**film**](#lboxdlib.parsers.activity.ReviewActivity.film) (<code>[FilmRef](#lboxdlib.parsers.activity.FilmRef) | None</code>) – 
- [**fullTextUrl**](#lboxdlib.parsers.activity.ReviewActivity.fullTextUrl) (<code>[str](#str) | None</code>) – 
- [**kind**](#lboxdlib.parsers.activity.ReviewActivity.kind) (<code>[ActivityKind](#lboxdlib.parsers.activity.ActivityKind)</code>) – 
- [**likedFilm**](#lboxdlib.parsers.activity.ReviewActivity.likedFilm) (<code>[bool](#bool) | None</code>) – 
- [**likedReviewByMe**](#lboxdlib.parsers.activity.ReviewActivity.likedReviewByMe) (<code>[bool](#bool) | None</code>) – 
- [**likesCount**](#lboxdlib.parsers.activity.ReviewActivity.likesCount) (<code>[int](#int) | None</code>) – 
- [**likesUrl**](#lboxdlib.parsers.activity.ReviewActivity.likesUrl) (<code>[str](#str) | None</code>) – 
- [**needsHydrationForLikeState**](#lboxdlib.parsers.activity.ReviewActivity.needsHydrationForLikeState) (<code>[bool](#bool)</code>) – 
- [**ownerDisplayName**](#lboxdlib.parsers.activity.ReviewActivity.ownerDisplayName) (<code>[str](#str) | None</code>) – 
- [**ownerSlug**](#lboxdlib.parsers.activity.ReviewActivity.ownerSlug) (<code>[str](#str) | None</code>) – 
- [**rating**](#lboxdlib.parsers.activity.ReviewActivity.rating) (<code>[float](#float) | None</code>) – 
- [**ratingText**](#lboxdlib.parsers.activity.ReviewActivity.ratingText) (<code>[str](#str) | None</code>) – 
- [**rawHtml**](#lboxdlib.parsers.activity.ReviewActivity.rawHtml) (<code>[str](#str) | None</code>) – 
- [**rawText**](#lboxdlib.parsers.activity.ReviewActivity.rawText) (<code>[str](#str) | None</code>) – 
- [**reviewHtml**](#lboxdlib.parsers.activity.ReviewActivity.reviewHtml) (<code>[str](#str) | None</code>) – 
- [**reviewLid**](#lboxdlib.parsers.activity.ReviewActivity.reviewLid) (<code>[str](#str) | None</code>) – 
- [**reviewText**](#lboxdlib.parsers.activity.ReviewActivity.reviewText) (<code>[str](#str) | None</code>) – 
- [**reviewUrl**](#lboxdlib.parsers.activity.ReviewActivity.reviewUrl) (<code>[str](#str) | None</code>) – 
- [**rowClasses**](#lboxdlib.parsers.activity.ReviewActivity.rowClasses) (<code>[tuple](#tuple)[[str](#str), ...]</code>) – 
- [**tags**](#lboxdlib.parsers.activity.ReviewActivity.tags) (<code>[list](#list)[[str](#str)]</code>) – 
- [**viewingAction**](#lboxdlib.parsers.activity.ReviewActivity.viewingAction) (<code>[str](#str) | None</code>) – 
- [**viewingId**](#lboxdlib.parsers.activity.ReviewActivity.viewingId) (<code>[int](#int) | None</code>) – 
- [**viewingUid**](#lboxdlib.parsers.activity.ReviewActivity.viewingUid) (<code>[str](#str) | None</code>) – 

###### `lboxdlib.parsers.activity.ReviewActivity.activityId`

```python
activityId: str | None
```

###### `lboxdlib.parsers.activity.ReviewActivity.actor`

```python
actor: ActivityActor | None
```

###### `lboxdlib.parsers.activity.ReviewActivity.commentsCount`

```python
commentsCount: int | None = None
```

###### `lboxdlib.parsers.activity.ReviewActivity.commentsUrl`

```python
commentsUrl: str | None = None
```

###### `lboxdlib.parsers.activity.ReviewActivity.datetime`

```python
datetime: str | None
```

###### `lboxdlib.parsers.activity.ReviewActivity.film`

```python
film: FilmRef | None = None
```

###### `lboxdlib.parsers.activity.ReviewActivity.fullTextUrl`

```python
fullTextUrl: str | None = None
```

###### `lboxdlib.parsers.activity.ReviewActivity.kind`

```python
kind: ActivityKind
```

###### `lboxdlib.parsers.activity.ReviewActivity.likedFilm`

```python
likedFilm: bool | None = None
```

###### `lboxdlib.parsers.activity.ReviewActivity.likedReviewByMe`

```python
likedReviewByMe: bool | None = None
```

###### `lboxdlib.parsers.activity.ReviewActivity.likesCount`

```python
likesCount: int | None = None
```

###### `lboxdlib.parsers.activity.ReviewActivity.likesUrl`

```python
likesUrl: str | None = None
```

###### `lboxdlib.parsers.activity.ReviewActivity.needsHydrationForLikeState`

```python
needsHydrationForLikeState: bool = True
```

###### `lboxdlib.parsers.activity.ReviewActivity.ownerDisplayName`

```python
ownerDisplayName: str | None = None
```

###### `lboxdlib.parsers.activity.ReviewActivity.ownerSlug`

```python
ownerSlug: str | None = None
```

###### `lboxdlib.parsers.activity.ReviewActivity.rating`

```python
rating: float | None = None
```

###### `lboxdlib.parsers.activity.ReviewActivity.ratingText`

```python
ratingText: str | None = None
```

###### `lboxdlib.parsers.activity.ReviewActivity.rawHtml`

```python
rawHtml: str | None = None
```

###### `lboxdlib.parsers.activity.ReviewActivity.rawText`

```python
rawText: str | None = None
```

###### `lboxdlib.parsers.activity.ReviewActivity.reviewHtml`

```python
reviewHtml: str | None = None
```

###### `lboxdlib.parsers.activity.ReviewActivity.reviewLid`

```python
reviewLid: str | None = None
```

###### `lboxdlib.parsers.activity.ReviewActivity.reviewText`

```python
reviewText: str | None = None
```

###### `lboxdlib.parsers.activity.ReviewActivity.reviewUrl`

```python
reviewUrl: str | None = None
```

###### `lboxdlib.parsers.activity.ReviewActivity.rowClasses`

```python
rowClasses: tuple[str, ...] = field(default_factory=tuple)
```

###### `lboxdlib.parsers.activity.ReviewActivity.tags`

```python
tags: list[str] = field(default_factory=list)
```

###### `lboxdlib.parsers.activity.ReviewActivity.viewingAction`

```python
viewingAction: str | None = None
```

###### `lboxdlib.parsers.activity.ReviewActivity.viewingId`

```python
viewingId: int | None = None
```

###### `lboxdlib.parsers.activity.ReviewActivity.viewingUid`

```python
viewingUid: str | None = None
```

##### `lboxdlib.parsers.activity.ReviewReferenceActivity`

```python
ReviewReferenceActivity(kind, activityId, actor, datetime, rowClasses=tuple(), rawText=None, rawHtml=None, action=None, reviewOwnerSlug=None, reviewOwnerDisplayName=None, film=None, reviewUrl=None, rating=None, ratingText=None, commentId=None, commentUid=None, commentText=None, commentHtml=None, commentFullTextUrl=None)
```

Bases: <code>[ActivityBase](#lboxdlib.parsers.activity.ActivityBase)</code>

Compact row that references a review but does not embed the review object.

**Attributes:**

- [**action**](#lboxdlib.parsers.activity.ReviewReferenceActivity.action) (<code>[str](#str) | None</code>) – 
- [**activityId**](#lboxdlib.parsers.activity.ReviewReferenceActivity.activityId) (<code>[str](#str) | None</code>) – 
- [**actor**](#lboxdlib.parsers.activity.ReviewReferenceActivity.actor) (<code>[ActivityActor](#lboxdlib.parsers.activity.ActivityActor) | None</code>) – 
- [**commentFullTextUrl**](#lboxdlib.parsers.activity.ReviewReferenceActivity.commentFullTextUrl) (<code>[str](#str) | None</code>) – 
- [**commentHtml**](#lboxdlib.parsers.activity.ReviewReferenceActivity.commentHtml) (<code>[str](#str) | None</code>) – 
- [**commentId**](#lboxdlib.parsers.activity.ReviewReferenceActivity.commentId) (<code>[str](#str) | None</code>) – 
- [**commentText**](#lboxdlib.parsers.activity.ReviewReferenceActivity.commentText) (<code>[str](#str) | None</code>) – 
- [**commentUid**](#lboxdlib.parsers.activity.ReviewReferenceActivity.commentUid) (<code>[str](#str) | None</code>) – 
- [**datetime**](#lboxdlib.parsers.activity.ReviewReferenceActivity.datetime) (<code>[str](#str) | None</code>) – 
- [**film**](#lboxdlib.parsers.activity.ReviewReferenceActivity.film) (<code>[FilmRef](#lboxdlib.parsers.activity.FilmRef) | None</code>) – 
- [**kind**](#lboxdlib.parsers.activity.ReviewReferenceActivity.kind) (<code>[ActivityKind](#lboxdlib.parsers.activity.ActivityKind)</code>) – 
- [**rating**](#lboxdlib.parsers.activity.ReviewReferenceActivity.rating) (<code>[float](#float) | None</code>) – 
- [**ratingText**](#lboxdlib.parsers.activity.ReviewReferenceActivity.ratingText) (<code>[str](#str) | None</code>) – 
- [**rawHtml**](#lboxdlib.parsers.activity.ReviewReferenceActivity.rawHtml) (<code>[str](#str) | None</code>) – 
- [**rawText**](#lboxdlib.parsers.activity.ReviewReferenceActivity.rawText) (<code>[str](#str) | None</code>) – 
- [**reviewOwnerDisplayName**](#lboxdlib.parsers.activity.ReviewReferenceActivity.reviewOwnerDisplayName) (<code>[str](#str) | None</code>) – 
- [**reviewOwnerSlug**](#lboxdlib.parsers.activity.ReviewReferenceActivity.reviewOwnerSlug) (<code>[str](#str) | None</code>) – 
- [**reviewUrl**](#lboxdlib.parsers.activity.ReviewReferenceActivity.reviewUrl) (<code>[str](#str) | None</code>) – 
- [**rowClasses**](#lboxdlib.parsers.activity.ReviewReferenceActivity.rowClasses) (<code>[tuple](#tuple)[[str](#str), ...]</code>) – 

###### `lboxdlib.parsers.activity.ReviewReferenceActivity.action`

```python
action: str | None = None
```

###### `lboxdlib.parsers.activity.ReviewReferenceActivity.activityId`

```python
activityId: str | None
```

###### `lboxdlib.parsers.activity.ReviewReferenceActivity.actor`

```python
actor: ActivityActor | None
```

###### `lboxdlib.parsers.activity.ReviewReferenceActivity.commentFullTextUrl`

```python
commentFullTextUrl: str | None = None
```

###### `lboxdlib.parsers.activity.ReviewReferenceActivity.commentHtml`

```python
commentHtml: str | None = None
```

###### `lboxdlib.parsers.activity.ReviewReferenceActivity.commentId`

```python
commentId: str | None = None
```

###### `lboxdlib.parsers.activity.ReviewReferenceActivity.commentText`

```python
commentText: str | None = None
```

###### `lboxdlib.parsers.activity.ReviewReferenceActivity.commentUid`

```python
commentUid: str | None = None
```

###### `lboxdlib.parsers.activity.ReviewReferenceActivity.datetime`

```python
datetime: str | None
```

###### `lboxdlib.parsers.activity.ReviewReferenceActivity.film`

```python
film: FilmRef | None = None
```

###### `lboxdlib.parsers.activity.ReviewReferenceActivity.kind`

```python
kind: ActivityKind
```

###### `lboxdlib.parsers.activity.ReviewReferenceActivity.rating`

```python
rating: float | None = None
```

###### `lboxdlib.parsers.activity.ReviewReferenceActivity.ratingText`

```python
ratingText: str | None = None
```

###### `lboxdlib.parsers.activity.ReviewReferenceActivity.rawHtml`

```python
rawHtml: str | None = None
```

###### `lboxdlib.parsers.activity.ReviewReferenceActivity.rawText`

```python
rawText: str | None = None
```

###### `lboxdlib.parsers.activity.ReviewReferenceActivity.reviewOwnerDisplayName`

```python
reviewOwnerDisplayName: str | None = None
```

###### `lboxdlib.parsers.activity.ReviewReferenceActivity.reviewOwnerSlug`

```python
reviewOwnerSlug: str | None = None
```

###### `lboxdlib.parsers.activity.ReviewReferenceActivity.reviewUrl`

```python
reviewUrl: str | None = None
```

###### `lboxdlib.parsers.activity.ReviewReferenceActivity.rowClasses`

```python
rowClasses: tuple[str, ...] = field(default_factory=tuple)
```

##### `lboxdlib.parsers.activity.UnknownActivity`

```python
UnknownActivity(kind, activityId, actor, datetime, rowClasses=tuple(), rawText=None, rawHtml=None, reason=None)
```

Bases: <code>[ActivityBase](#lboxdlib.parsers.activity.ActivityBase)</code>

**Attributes:**

- [**activityId**](#lboxdlib.parsers.activity.UnknownActivity.activityId) (<code>[str](#str) | None</code>) – 
- [**actor**](#lboxdlib.parsers.activity.UnknownActivity.actor) (<code>[ActivityActor](#lboxdlib.parsers.activity.ActivityActor) | None</code>) – 
- [**datetime**](#lboxdlib.parsers.activity.UnknownActivity.datetime) (<code>[str](#str) | None</code>) – 
- [**kind**](#lboxdlib.parsers.activity.UnknownActivity.kind) (<code>[ActivityKind](#lboxdlib.parsers.activity.ActivityKind)</code>) – 
- [**rawHtml**](#lboxdlib.parsers.activity.UnknownActivity.rawHtml) (<code>[str](#str) | None</code>) – 
- [**rawText**](#lboxdlib.parsers.activity.UnknownActivity.rawText) (<code>[str](#str) | None</code>) – 
- [**reason**](#lboxdlib.parsers.activity.UnknownActivity.reason) (<code>[str](#str) | None</code>) – 
- [**rowClasses**](#lboxdlib.parsers.activity.UnknownActivity.rowClasses) (<code>[tuple](#tuple)[[str](#str), ...]</code>) – 

###### `lboxdlib.parsers.activity.UnknownActivity.activityId`

```python
activityId: str | None
```

###### `lboxdlib.parsers.activity.UnknownActivity.actor`

```python
actor: ActivityActor | None
```

###### `lboxdlib.parsers.activity.UnknownActivity.datetime`

```python
datetime: str | None
```

###### `lboxdlib.parsers.activity.UnknownActivity.kind`

```python
kind: ActivityKind
```

###### `lboxdlib.parsers.activity.UnknownActivity.rawHtml`

```python
rawHtml: str | None = None
```

###### `lboxdlib.parsers.activity.UnknownActivity.rawText`

```python
rawText: str | None = None
```

###### `lboxdlib.parsers.activity.UnknownActivity.reason`

```python
reason: str | None = None
```

###### `lboxdlib.parsers.activity.UnknownActivity.rowClasses`

```python
rowClasses: tuple[str, ...] = field(default_factory=tuple)
```

##### `lboxdlib.parsers.activity.WatchlistActivity`

```python
WatchlistActivity(kind, activityId, actor, datetime, rowClasses=tuple(), rawText=None, rawHtml=None, action=None, film=None, targetUrl=None)
```

Bases: <code>[ActivityBase](#lboxdlib.parsers.activity.ActivityBase)</code>

**Attributes:**

- [**action**](#lboxdlib.parsers.activity.WatchlistActivity.action) (<code>[str](#str) | None</code>) – 
- [**activityId**](#lboxdlib.parsers.activity.WatchlistActivity.activityId) (<code>[str](#str) | None</code>) – 
- [**actor**](#lboxdlib.parsers.activity.WatchlistActivity.actor) (<code>[ActivityActor](#lboxdlib.parsers.activity.ActivityActor) | None</code>) – 
- [**datetime**](#lboxdlib.parsers.activity.WatchlistActivity.datetime) (<code>[str](#str) | None</code>) – 
- [**film**](#lboxdlib.parsers.activity.WatchlistActivity.film) (<code>[FilmRef](#lboxdlib.parsers.activity.FilmRef) | None</code>) – 
- [**kind**](#lboxdlib.parsers.activity.WatchlistActivity.kind) (<code>[ActivityKind](#lboxdlib.parsers.activity.ActivityKind)</code>) – 
- [**rawHtml**](#lboxdlib.parsers.activity.WatchlistActivity.rawHtml) (<code>[str](#str) | None</code>) – 
- [**rawText**](#lboxdlib.parsers.activity.WatchlistActivity.rawText) (<code>[str](#str) | None</code>) – 
- [**rowClasses**](#lboxdlib.parsers.activity.WatchlistActivity.rowClasses) (<code>[tuple](#tuple)[[str](#str), ...]</code>) – 
- [**targetUrl**](#lboxdlib.parsers.activity.WatchlistActivity.targetUrl) (<code>[str](#str) | None</code>) – 

###### `lboxdlib.parsers.activity.WatchlistActivity.action`

```python
action: str | None = None
```

###### `lboxdlib.parsers.activity.WatchlistActivity.activityId`

```python
activityId: str | None
```

###### `lboxdlib.parsers.activity.WatchlistActivity.actor`

```python
actor: ActivityActor | None
```

###### `lboxdlib.parsers.activity.WatchlistActivity.datetime`

```python
datetime: str | None
```

###### `lboxdlib.parsers.activity.WatchlistActivity.film`

```python
film: FilmRef | None = None
```

###### `lboxdlib.parsers.activity.WatchlistActivity.kind`

```python
kind: ActivityKind
```

###### `lboxdlib.parsers.activity.WatchlistActivity.rawHtml`

```python
rawHtml: str | None = None
```

###### `lboxdlib.parsers.activity.WatchlistActivity.rawText`

```python
rawText: str | None = None
```

###### `lboxdlib.parsers.activity.WatchlistActivity.rowClasses`

```python
rowClasses: tuple[str, ...] = field(default_factory=tuple)
```

###### `lboxdlib.parsers.activity.WatchlistActivity.targetUrl`

```python
targetUrl: str | None = None
```

##### `lboxdlib.parsers.activity.activity_from_row`

```python
activity_from_row(row, *, include_raw_html=False)
```

##### `lboxdlib.parsers.activity.as_dicts`

```python
as_dicts(items)
```

##### `lboxdlib.parsers.activity.extract_activity`

```python
extract_activity(html_doc, *, session=None, include_raw_html=False, hydrate_likes=True, strict_hydration=True, metadata_batch_size=100, referer='https://letterboxd.com/activity/')
```

Parse one Letterboxd activity page/fragment.

``session`` is only required when ``hydrate_likes=True`` and at least one
full embedded ReviewActivity row is present.

For full ReviewActivity rows, hydrate_likes=True means likedReviewByMe must
become True or False. Leaving it as None is treated as an error in strict
mode.

##### `lboxdlib.parsers.activity.extract_activity_items`

```python
extract_activity_items(html_doc, *, session=None, include_raw_html=False, hydrate_likes=True, strict_hydration=True, metadata_batch_size=100, referer='https://letterboxd.com/activity/')
```

##### `lboxdlib.parsers.activity.hydrate_review_likes`

```python
hydrate_review_likes(session, items, *, strict=True, batch_size=100, referer='https://letterboxd.com/activity/')
```

Hydrate likedReviewByMe for full ReviewActivity items.

Full ReviewActivity rows contain ``viewing:<id>`` values. The metadata
endpoint returns the subset of requested viewing IDs liked by the signed-in
viewer. Therefore, for every requested viewingUid:

    uid in response["liked"] -> True
    uid absent from response["liked"] -> False

Compact ReviewReferenceActivity rows are ignored because they do not contain
viewing UIDs.

##### `lboxdlib.parsers.activity.iter_activity_rows`

```python
iter_activity_rows(html_doc)
```

##### `lboxdlib.parsers.activity.iter_activity_rows_from_soup`

```python
iter_activity_rows_from_soup(soup)
```

Return real activity rows only.

Ad placeholders may have classes like ``activity-row -review`` but are divs
with no data-activity-id. They are intentionally ignored.

#### `lboxdlib.parsers.activity_summary`

Serializable summary records for Letterboxd activity feeds.

``ActivitySummary.from_activities`` accepts either the activity dataclasses used
by the activity parser or dictionaries produced from them with
``dataclasses.asdict`` / ``json.loads``.

Example::

    import json
    from dataclasses import asdict

    summary = ActivitySummary.from_activities(activities)
    print(json.dumps(asdict(summary), ensure_ascii=False, indent=4))

**Classes:**

- [**ActivitySummary**](#lboxdlib.parsers.activity_summary.ActivitySummary) – A JSON-safe report derived from one subject user's activity feed.
- [**AssignedRating**](#lboxdlib.parsers.activity_summary.AssignedRating) – 
- [**ReferencedFilm**](#lboxdlib.parsers.activity_summary.ReferencedFilm) – 
- [**ReferencedUser**](#lboxdlib.parsers.activity_summary.ReferencedUser) – 

##### `lboxdlib.parsers.activity_summary.ActivitySummary`

```python
ActivitySummary(subjectSlug, subjectDisplayName, likedReviewsCount, likedListsCount, followedUsersCount, referencedUsers, commentTexts, reviewTexts, assignedRatings, otherFilms, subjectPronouns=None, subjectGender=None)
```

A JSON-safe report derived from one subject user's activity feed.

**Functions:**

- [**format_for_human**](#lboxdlib.parsers.activity_summary.ActivitySummary.format_for_human) – Return a readable plain-text rendering of the summary.
- [**from_activities**](#lboxdlib.parsers.activity_summary.ActivitySummary.from_activities) – Build a summary from activity objects or activity dictionaries.

**Attributes:**

- [**assignedRatings**](#lboxdlib.parsers.activity_summary.ActivitySummary.assignedRatings) (<code>[list](#list)[[AssignedRating](#lboxdlib.parsers.activity_summary.AssignedRating)]</code>) – 
- [**commentTexts**](#lboxdlib.parsers.activity_summary.ActivitySummary.commentTexts) (<code>[list](#list)[[str](#str)]</code>) – 
- [**followedUsersCount**](#lboxdlib.parsers.activity_summary.ActivitySummary.followedUsersCount) (<code>[int](#int)</code>) – 
- [**likedListsCount**](#lboxdlib.parsers.activity_summary.ActivitySummary.likedListsCount) (<code>[int](#int)</code>) – 
- [**likedReviewsCount**](#lboxdlib.parsers.activity_summary.ActivitySummary.likedReviewsCount) (<code>[int](#int)</code>) – 
- [**otherFilms**](#lboxdlib.parsers.activity_summary.ActivitySummary.otherFilms) (<code>[list](#list)[[ReferencedFilm](#lboxdlib.parsers.activity_summary.ReferencedFilm)]</code>) – 
- [**referencedUsers**](#lboxdlib.parsers.activity_summary.ActivitySummary.referencedUsers) (<code>[list](#list)[[ReferencedUser](#lboxdlib.parsers.activity_summary.ReferencedUser)]</code>) – 
- [**reviewTexts**](#lboxdlib.parsers.activity_summary.ActivitySummary.reviewTexts) (<code>[list](#list)[[str](#str)]</code>) – 
- [**subjectDisplayName**](#lboxdlib.parsers.activity_summary.ActivitySummary.subjectDisplayName) (<code>[str](#str) | None</code>) – 
- [**subjectGender**](#lboxdlib.parsers.activity_summary.ActivitySummary.subjectGender) (<code>[str](#str) | None</code>) – 
- [**subjectPronouns**](#lboxdlib.parsers.activity_summary.ActivitySummary.subjectPronouns) (<code>[str](#str) | None</code>) – 
- [**subjectSlug**](#lboxdlib.parsers.activity_summary.ActivitySummary.subjectSlug) (<code>[str](#str) | None</code>) – 

###### `lboxdlib.parsers.activity_summary.ActivitySummary.assignedRatings`

```python
assignedRatings: list[AssignedRating]
```

###### `lboxdlib.parsers.activity_summary.ActivitySummary.commentTexts`

```python
commentTexts: list[str]
```

###### `lboxdlib.parsers.activity_summary.ActivitySummary.followedUsersCount`

```python
followedUsersCount: int
```

###### `lboxdlib.parsers.activity_summary.ActivitySummary.format_for_human`

```python
format_for_human()
```

Return a readable plain-text rendering of the summary.

###### `lboxdlib.parsers.activity_summary.ActivitySummary.from_activities`

```python
from_activities(activities, *, subject_slug=None)
```

Build a summary from activity objects or activity dictionaries.

``subject_slug`` is optional for a normal single-user activity feed. If
omitted, the subject is inferred from the most frequent ``actor.slug``;
feeds without actors fall back to the most frequent ``ownerSlug``.

Duplicate non-null activity IDs are counted only once. Text and rating
lists preserve feed order. Referenced users and other films are unique
by slug and preserve their first appearance.

###### `lboxdlib.parsers.activity_summary.ActivitySummary.likedListsCount`

```python
likedListsCount: int
```

###### `lboxdlib.parsers.activity_summary.ActivitySummary.likedReviewsCount`

```python
likedReviewsCount: int
```

###### `lboxdlib.parsers.activity_summary.ActivitySummary.otherFilms`

```python
otherFilms: list[ReferencedFilm]
```

###### `lboxdlib.parsers.activity_summary.ActivitySummary.referencedUsers`

```python
referencedUsers: list[ReferencedUser]
```

###### `lboxdlib.parsers.activity_summary.ActivitySummary.reviewTexts`

```python
reviewTexts: list[str]
```

###### `lboxdlib.parsers.activity_summary.ActivitySummary.subjectDisplayName`

```python
subjectDisplayName: str | None
```

###### `lboxdlib.parsers.activity_summary.ActivitySummary.subjectGender`

```python
subjectGender: str | None = None
```

###### `lboxdlib.parsers.activity_summary.ActivitySummary.subjectPronouns`

```python
subjectPronouns: str | None = None
```

###### `lboxdlib.parsers.activity_summary.ActivitySummary.subjectSlug`

```python
subjectSlug: str | None
```

##### `lboxdlib.parsers.activity_summary.AssignedRating`

```python
AssignedRating(title, slug, rating)
```

**Attributes:**

- [**rating**](#lboxdlib.parsers.activity_summary.AssignedRating.rating) (<code>[float](#float)</code>) – 
- [**slug**](#lboxdlib.parsers.activity_summary.AssignedRating.slug) (<code>[str](#str) | None</code>) – 
- [**title**](#lboxdlib.parsers.activity_summary.AssignedRating.title) (<code>[str](#str) | None</code>) – 

###### `lboxdlib.parsers.activity_summary.AssignedRating.rating`

```python
rating: float
```

###### `lboxdlib.parsers.activity_summary.AssignedRating.slug`

```python
slug: str | None
```

###### `lboxdlib.parsers.activity_summary.AssignedRating.title`

```python
title: str | None
```

##### `lboxdlib.parsers.activity_summary.ReferencedFilm`

```python
ReferencedFilm(title, slug)
```

**Attributes:**

- [**slug**](#lboxdlib.parsers.activity_summary.ReferencedFilm.slug) (<code>[str](#str) | None</code>) – 
- [**title**](#lboxdlib.parsers.activity_summary.ReferencedFilm.title) (<code>[str](#str) | None</code>) – 

###### `lboxdlib.parsers.activity_summary.ReferencedFilm.slug`

```python
slug: str | None
```

###### `lboxdlib.parsers.activity_summary.ReferencedFilm.title`

```python
title: str | None
```

##### `lboxdlib.parsers.activity_summary.ReferencedUser`

```python
ReferencedUser(slug, displayName, gender=None, pronouns=None)
```

**Attributes:**

- [**displayName**](#lboxdlib.parsers.activity_summary.ReferencedUser.displayName) (<code>[str](#str) | None</code>) – 
- [**gender**](#lboxdlib.parsers.activity_summary.ReferencedUser.gender) (<code>[str](#str) | None</code>) – 
- [**pronouns**](#lboxdlib.parsers.activity_summary.ReferencedUser.pronouns) (<code>[str](#str) | None</code>) – 
- [**slug**](#lboxdlib.parsers.activity_summary.ReferencedUser.slug) (<code>[str](#str)</code>) – 

###### `lboxdlib.parsers.activity_summary.ReferencedUser.displayName`

```python
displayName: str | None
```

###### `lboxdlib.parsers.activity_summary.ReferencedUser.gender`

```python
gender: str | None = None
```

###### `lboxdlib.parsers.activity_summary.ReferencedUser.pronouns`

```python
pronouns: str | None = None
```

###### `lboxdlib.parsers.activity_summary.ReferencedUser.slug`

```python
slug: str
```

#### `lboxdlib.parsers.comments`

Parsers for Letterboxd review-comment HTML fragments.

Letterboxd exposes the same ``<ul class="comment-list">`` shape from two
observed endpoints:

* the CSI comments-section response, which is a full thread snapshot;
* ``/ajax/viewing:{id}/comments/?since=...``, which is a delta containing only
  comments whose state has changed since the supplied timestamp.

Deleted comments remain present as tombstone ``<li>`` records, while the
collection's ``data-num-comments`` value counts active comments.

**Functions:**

- [**extract_comments**](#lboxdlib.parsers.comments.extract_comments) – Parse a Letterboxd comment-list snapshot or delta fragment.

##### `lboxdlib.parsers.comments.extract_comments`

```python
extract_comments(html)
```

Parse a Letterboxd comment-list snapshot or delta fragment.

#### `lboxdlib.parsers.diary`

Parse diary-table HTML without fetching review pages or changing account state.

**Functions:**

- [**extract_diary**](#lboxdlib.parsers.diary.extract_diary) – Extract diary viewings in page order, preserving repeat viewings.

##### `lboxdlib.parsers.diary.extract_diary`

```python
extract_diary(html)
```

Extract diary viewings in page order, preserving repeat viewings.

Review text, tags, and aggregate watched/watchlist state remain unknown.
``review_url`` records the review link when present; ``url`` records the
viewing link even when there is no written review. Ratings retain the
existing DiaryEntry integer 1–10 scale (zero/unrated becomes None).

#### `lboxdlib.parsers.extract_activity`

```python
extract_activity(html_doc, *, session=None, include_raw_html=False, hydrate_likes=True, strict_hydration=True, metadata_batch_size=100, referer='https://letterboxd.com/activity/')
```

Parse one Letterboxd activity page/fragment.

``session`` is only required when ``hydrate_likes=True`` and at least one
full embedded ReviewActivity row is present.

For full ReviewActivity rows, hydrate_likes=True means likedReviewByMe must
become True or False. Leaving it as None is treated as an error in strict
mode.

#### `lboxdlib.parsers.extract_activity_items`

```python
extract_activity_items(html_doc, *, session=None, include_raw_html=False, hydrate_likes=True, strict_hydration=True, metadata_batch_size=100, referer='https://letterboxd.com/activity/')
```

#### `lboxdlib.parsers.extract_comments`

```python
extract_comments(html)
```

Parse a Letterboxd comment-list snapshot or delta fragment.

#### `lboxdlib.parsers.extract_diary`

```python
extract_diary(html)
```

Extract diary viewings in page order, preserving repeat viewings.

Review text, tags, and aggregate watched/watchlist state remain unknown.
``review_url`` records the review link when present; ``url`` records the
viewing link even when there is no written review. Ratings retain the
existing DiaryEntry integer 1–10 scale (zero/unrated becomes None).

#### `lboxdlib.parsers.extract_films`

```python
extract_films(page)
```

Extract incomplete FilmSummary records from visible LazyPosters.

For fully hydrated Letterboxd FilmSummary records, fetch lids with
extract_lids()/page_handling.fetch_lids() and pass them through FilmHydrator.

#### `lboxdlib.parsers.extract_lids`

```python
extract_lids(page)
```

#### `lboxdlib.parsers.extract_member_summaries`

```python
extract_member_summaries(html)
```

Extract all basic MemberSummary records from a Letterboxd page/fragment
containing person-summary DOM blocks.

#### `lboxdlib.parsers.extract_reviews`

```python
extract_reviews(html)
```

Extract ReviewSummary objects from a Letterboxd reviews page.

<details class="handles" open markdown="1">
<summary>Handles</summary>

1. /{user}/reviews/
2. /{user}/film/{film}/reviews/
3. /{user}/film/{film}/ or /{user}/film/{film}/{n}/ full review pages

</details>

#### `lboxdlib.parsers.extract_tags`

```python
extract_tags(html)
```

Extract tags from a full review page or Letterboxd search results.

#### `lboxdlib.parsers.extract_user_slugs`

```python
extract_user_slugs(html)
```

Return unique member slugs from a Letterboxd page/fragment.

#### `lboxdlib.parsers.extract_users`

```python
extract_users(html)
```

Extract UserSummary objects from a Letterboxd HTML page/fragment.

#### `lboxdlib.parsers.films`

**Functions:**

- [**extract_films**](#lboxdlib.parsers.films.extract_films) – Extract incomplete FilmSummary records from visible LazyPosters.
- [**extract_lids**](#lboxdlib.parsers.films.extract_lids) – 
- [**film_from_lazy_poster**](#lboxdlib.parsers.films.film_from_lazy_poster) – 
- [**film_summary_from_lazy_poster**](#lboxdlib.parsers.films.film_summary_from_lazy_poster) – Build an incomplete FilmSummary from a Letterboxd LazyPoster.
- [**is_list_preview_lazy_poster**](#lboxdlib.parsers.films.is_list_preview_lazy_poster) – True for LazyPoster nodes inside Letterboxd list preview cards,
- [**lazy_posters_from_page**](#lboxdlib.parsers.films.lazy_posters_from_page) – 
- [**lid_from_lazy_poster**](#lboxdlib.parsers.films.lid_from_lazy_poster) – 

**Attributes:**

- [**BASE_LBXD_URL**](#lboxdlib.parsers.films.BASE_LBXD_URL) – 

##### `lboxdlib.parsers.films.BASE_LBXD_URL`

```python
BASE_LBXD_URL = 'https://letterboxd.com'
```

##### `lboxdlib.parsers.films.extract_films`

```python
extract_films(page)
```

Extract incomplete FilmSummary records from visible LazyPosters.

For fully hydrated Letterboxd FilmSummary records, fetch lids with
extract_lids()/page_handling.fetch_lids() and pass them through FilmHydrator.

##### `lboxdlib.parsers.films.extract_lids`

```python
extract_lids(page)
```

##### `lboxdlib.parsers.films.film_from_lazy_poster`

```python
film_from_lazy_poster(tag, user=None)
```

##### `lboxdlib.parsers.films.film_summary_from_lazy_poster`

```python
film_summary_from_lazy_poster(tag)
```

Build an incomplete FilmSummary from a Letterboxd LazyPoster.

This intentionally creates only the information available in the page DOM.
Use FilmHydrator with the film lid for the complete FilmSummary record.

##### `lboxdlib.parsers.films.is_list_preview_lazy_poster`

```python
is_list_preview_lazy_poster(tag)
```

True for LazyPoster nodes inside Letterboxd list preview cards,
such as sidebar 'Cloned from…' / related-list poster stacks.

##### `lboxdlib.parsers.films.lazy_posters_from_page`

```python
lazy_posters_from_page(page)
```

##### `lboxdlib.parsers.films.lid_from_lazy_poster`

```python
lid_from_lazy_poster(tag)
```

#### `lboxdlib.parsers.member_summary_from_dom`

```python
member_summary_from_dom(summary)
```

Parse one Letterboxd <div class="person-summary"> block into a basic
MemberSummary.

<details class="the-dom-blocks-currently-expose" open markdown="1">
<summary>The DOM blocks currently expose</summary>

- slug/profile href
- display name
- avatar URL
- sometimes username through follow-button wrapper

</details>

They do not expose profile location, website, bio, pronoun, poster prefs,
includeInMembers, or adultContent, so those stay as defaults / blanks.

#### `lboxdlib.parsers.members`

**Functions:**

- [**extract_member_summaries**](#lboxdlib.parsers.members.extract_member_summaries) – Extract all basic MemberSummary records from a Letterboxd page/fragment
- [**member_summary_from_dom**](#lboxdlib.parsers.members.member_summary_from_dom) – Parse one Letterboxd <div class="person-summary"> block into a basic

##### `lboxdlib.parsers.members.extract_member_summaries`

```python
extract_member_summaries(html)
```

Extract all basic MemberSummary records from a Letterboxd page/fragment
containing person-summary DOM blocks.

##### `lboxdlib.parsers.members.member_summary_from_dom`

```python
member_summary_from_dom(summary)
```

Parse one Letterboxd <div class="person-summary"> block into a basic
MemberSummary.

<details class="the-dom-blocks-currently-expose" open markdown="1">
<summary>The DOM blocks currently expose</summary>

- slug/profile href
- display name
- avatar URL
- sometimes username through follow-button wrapper

</details>

They do not expose profile location, website, bio, pronoun, poster prefs,
includeInMembers, or adultContent, so those stay as defaults / blanks.

#### `lboxdlib.parsers.reviews`

**Classes:**

- [**ReviewSummary**](#lboxdlib.parsers.reviews.ReviewSummary) – 

**Functions:**

- [**extract_reviews**](#lboxdlib.parsers.reviews.extract_reviews) – Extract ReviewSummary objects from a Letterboxd reviews page.

##### `lboxdlib.parsers.reviews.ReviewSummary`

```python
ReviewSummary(owner, ownerDisplayName, filmSlug, filmName, filmYear=None, filmLid=None, filmUid=None, viewingUid=None, viewingId=None, reviewLid=None, reviewUrl=None, reviewsUrl=None, reviewCountForFilm=None, isNumberedReview=False, date=None, viewingAction=None, rating=None, ratingText=None, likedFilm=False, reviewText=None, reviewHtml=None, fullTextUrl=None, likesCount=None, likesUrl=None, commentsCount=None, commentsUrl=None, tags=list(), tagDetails=list(), isFullReview=False)
```

**Functions:**

- [**from_dict**](#lboxdlib.parsers.reviews.ReviewSummary.from_dict) – 
- [**to_dict**](#lboxdlib.parsers.reviews.ReviewSummary.to_dict) – 

**Attributes:**

- [**commentsCount**](#lboxdlib.parsers.reviews.ReviewSummary.commentsCount) (<code>[int](#int) | None</code>) – 
- [**commentsUrl**](#lboxdlib.parsers.reviews.ReviewSummary.commentsUrl) (<code>[str](#str) | None</code>) – 
- [**date**](#lboxdlib.parsers.reviews.ReviewSummary.date) (<code>[str](#str) | None</code>) – 
- [**filmLid**](#lboxdlib.parsers.reviews.ReviewSummary.filmLid) (<code>[str](#str) | None</code>) – 
- [**filmName**](#lboxdlib.parsers.reviews.ReviewSummary.filmName) (<code>[str](#str) | None</code>) – 
- [**filmSlug**](#lboxdlib.parsers.reviews.ReviewSummary.filmSlug) (<code>[str](#str) | None</code>) – 
- [**filmUid**](#lboxdlib.parsers.reviews.ReviewSummary.filmUid) (<code>[str](#str) | None</code>) – 
- [**filmYear**](#lboxdlib.parsers.reviews.ReviewSummary.filmYear) (<code>[int](#int) | None</code>) – 
- [**fullTextUrl**](#lboxdlib.parsers.reviews.ReviewSummary.fullTextUrl) (<code>[str](#str) | None</code>) – 
- [**isFullReview**](#lboxdlib.parsers.reviews.ReviewSummary.isFullReview) (<code>[bool](#bool)</code>) – 
- [**isNumberedReview**](#lboxdlib.parsers.reviews.ReviewSummary.isNumberedReview) (<code>[bool](#bool)</code>) – 
- [**likedFilm**](#lboxdlib.parsers.reviews.ReviewSummary.likedFilm) (<code>[bool](#bool)</code>) – 
- [**likesCount**](#lboxdlib.parsers.reviews.ReviewSummary.likesCount) (<code>[int](#int) | None</code>) – 
- [**likesUrl**](#lboxdlib.parsers.reviews.ReviewSummary.likesUrl) (<code>[str](#str) | None</code>) – 
- [**owner**](#lboxdlib.parsers.reviews.ReviewSummary.owner) (<code>[str](#str) | None</code>) – 
- [**ownerDisplayName**](#lboxdlib.parsers.reviews.ReviewSummary.ownerDisplayName) (<code>[str](#str) | None</code>) – 
- [**rating**](#lboxdlib.parsers.reviews.ReviewSummary.rating) (<code>[float](#float) | None</code>) – 
- [**ratingText**](#lboxdlib.parsers.reviews.ReviewSummary.ratingText) (<code>[str](#str) | None</code>) – 
- [**reviewCountForFilm**](#lboxdlib.parsers.reviews.ReviewSummary.reviewCountForFilm) (<code>[int](#int) | None</code>) – 
- [**reviewHtml**](#lboxdlib.parsers.reviews.ReviewSummary.reviewHtml) (<code>[str](#str) | None</code>) – 
- [**reviewLid**](#lboxdlib.parsers.reviews.ReviewSummary.reviewLid) (<code>[str](#str) | None</code>) – 
- [**reviewText**](#lboxdlib.parsers.reviews.ReviewSummary.reviewText) (<code>[str](#str) | None</code>) – 
- [**reviewUrl**](#lboxdlib.parsers.reviews.ReviewSummary.reviewUrl) (<code>[str](#str) | None</code>) – 
- [**reviewsUrl**](#lboxdlib.parsers.reviews.ReviewSummary.reviewsUrl) (<code>[str](#str) | None</code>) – 
- [**tagDetails**](#lboxdlib.parsers.reviews.ReviewSummary.tagDetails) (<code>[list](#list)[[TagSummary](#lboxdlib.models.tags.TagSummary)]</code>) – 
- [**tags**](#lboxdlib.parsers.reviews.ReviewSummary.tags) (<code>[list](#list)[[str](#str)]</code>) – 
- [**viewingAction**](#lboxdlib.parsers.reviews.ReviewSummary.viewingAction) (<code>[str](#str) | None</code>) – 
- [**viewingId**](#lboxdlib.parsers.reviews.ReviewSummary.viewingId) (<code>[int](#int) | None</code>) – 
- [**viewingUid**](#lboxdlib.parsers.reviews.ReviewSummary.viewingUid) (<code>[str](#str) | None</code>) – 

###### `lboxdlib.parsers.reviews.ReviewSummary.commentsCount`

```python
commentsCount: int | None = None
```

###### `lboxdlib.parsers.reviews.ReviewSummary.commentsUrl`

```python
commentsUrl: str | None = None
```

###### `lboxdlib.parsers.reviews.ReviewSummary.date`

```python
date: str | None = None
```

###### `lboxdlib.parsers.reviews.ReviewSummary.filmLid`

```python
filmLid: str | None = None
```

###### `lboxdlib.parsers.reviews.ReviewSummary.filmName`

```python
filmName: str | None
```

###### `lboxdlib.parsers.reviews.ReviewSummary.filmSlug`

```python
filmSlug: str | None
```

###### `lboxdlib.parsers.reviews.ReviewSummary.filmUid`

```python
filmUid: str | None = None
```

###### `lboxdlib.parsers.reviews.ReviewSummary.filmYear`

```python
filmYear: int | None = None
```

###### `lboxdlib.parsers.reviews.ReviewSummary.from_dict`

```python
from_dict(data)
```

###### `lboxdlib.parsers.reviews.ReviewSummary.fullTextUrl`

```python
fullTextUrl: str | None = None
```

###### `lboxdlib.parsers.reviews.ReviewSummary.isFullReview`

```python
isFullReview: bool = False
```

###### `lboxdlib.parsers.reviews.ReviewSummary.isNumberedReview`

```python
isNumberedReview: bool = False
```

###### `lboxdlib.parsers.reviews.ReviewSummary.likedFilm`

```python
likedFilm: bool = False
```

###### `lboxdlib.parsers.reviews.ReviewSummary.likesCount`

```python
likesCount: int | None = None
```

###### `lboxdlib.parsers.reviews.ReviewSummary.likesUrl`

```python
likesUrl: str | None = None
```

###### `lboxdlib.parsers.reviews.ReviewSummary.owner`

```python
owner: str | None
```

###### `lboxdlib.parsers.reviews.ReviewSummary.ownerDisplayName`

```python
ownerDisplayName: str | None
```

###### `lboxdlib.parsers.reviews.ReviewSummary.rating`

```python
rating: float | None = None
```

###### `lboxdlib.parsers.reviews.ReviewSummary.ratingText`

```python
ratingText: str | None = None
```

###### `lboxdlib.parsers.reviews.ReviewSummary.reviewCountForFilm`

```python
reviewCountForFilm: int | None = None
```

###### `lboxdlib.parsers.reviews.ReviewSummary.reviewHtml`

```python
reviewHtml: str | None = None
```

###### `lboxdlib.parsers.reviews.ReviewSummary.reviewLid`

```python
reviewLid: str | None = None
```

###### `lboxdlib.parsers.reviews.ReviewSummary.reviewText`

```python
reviewText: str | None = None
```

###### `lboxdlib.parsers.reviews.ReviewSummary.reviewUrl`

```python
reviewUrl: str | None = None
```

###### `lboxdlib.parsers.reviews.ReviewSummary.reviewsUrl`

```python
reviewsUrl: str | None = None
```

###### `lboxdlib.parsers.reviews.ReviewSummary.tagDetails`

```python
tagDetails: list[TagSummary] = field(default_factory=list)
```

###### `lboxdlib.parsers.reviews.ReviewSummary.tags`

```python
tags: list[str] = field(default_factory=list)
```

###### `lboxdlib.parsers.reviews.ReviewSummary.to_dict`

```python
to_dict()
```

###### `lboxdlib.parsers.reviews.ReviewSummary.viewingAction`

```python
viewingAction: str | None = None
```

###### `lboxdlib.parsers.reviews.ReviewSummary.viewingId`

```python
viewingId: int | None = None
```

###### `lboxdlib.parsers.reviews.ReviewSummary.viewingUid`

```python
viewingUid: str | None = None
```

##### `lboxdlib.parsers.reviews.extract_reviews`

```python
extract_reviews(html)
```

Extract ReviewSummary objects from a Letterboxd reviews page.

<details class="handles" open markdown="1">
<summary>Handles</summary>

1. /{user}/reviews/
2. /{user}/film/{film}/reviews/
3. /{user}/film/{film}/ or /{user}/film/{film}/{n}/ full review pages

</details>

#### `lboxdlib.parsers.slugs_for_pronouns`

```python
slugs_for_pronouns(users, pronouns)
```

Return slugs for users whose established pronouns include ``pronouns``.

#### `lboxdlib.parsers.tags`

Parse tag links from review pages and search results.

**Functions:**

- [**extract_tags**](#lboxdlib.parsers.tags.extract_tags) – Extract tags from a full review page or Letterboxd search results.
- [**tags_from_review**](#lboxdlib.parsers.tags.tags_from_review) – 

**Attributes:**

- [**BASE_URL**](#lboxdlib.parsers.tags.BASE_URL) – 
- [**REVIEW_SECTION**](#lboxdlib.parsers.tags.REVIEW_SECTION) – 
- [**REVIEW_TAG_LINKS**](#lboxdlib.parsers.tags.REVIEW_TAG_LINKS) – 
- [**SEARCH_TAG_LINKS**](#lboxdlib.parsers.tags.SEARCH_TAG_LINKS) – 

##### `lboxdlib.parsers.tags.BASE_URL`

```python
BASE_URL = 'https://letterboxd.com'
```

##### `lboxdlib.parsers.tags.REVIEW_SECTION`

```python
REVIEW_SECTION = 'section.review.js-review'
```

##### `lboxdlib.parsers.tags.REVIEW_TAG_LINKS`

```python
REVIEW_TAG_LINKS = 'ul.tags a[href]'
```

##### `lboxdlib.parsers.tags.SEARCH_TAG_LINKS`

```python
SEARCH_TAG_LINKS = 'li.search-result.-tag h2.title-2 a[href]'
```

##### `lboxdlib.parsers.tags.extract_tags`

```python
extract_tags(html)
```

Extract tags from a full review page or Letterboxd search results.

##### `lboxdlib.parsers.tags.tags_from_review`

```python
tags_from_review(section)
```

#### `lboxdlib.parsers.users`

Letterboxd user/member extraction helpers.

This module parses standard Letterboxd member-list pages such as:

    /{user}/following/
    /{user}/followers/
    /members/
    /members/popular/
    /search/members/{query}/

Fetching/pagination is intentionally not handled here. Use
``lboxdlib.fetchers.pages.fetch_from_pages`` or the public
``lboxdlib.fetchers.users.fetch_users`` helper.

The parser is deliberately DOM-based and conservative: it extracts only member
summary blocks that Letterboxd renders as ``.person-summary``.

**Classes:**

- [**UserSummary**](#lboxdlib.parsers.users.UserSummary) – Normalized summary for a Letterboxd member/user.

**Functions:**

- [**extract_member_summaries**](#lboxdlib.parsers.users.extract_member_summaries) – Alias used by older fetcher code.
- [**extract_user_slugs**](#lboxdlib.parsers.users.extract_user_slugs) – Return unique member slugs from a Letterboxd page/fragment.
- [**extract_users**](#lboxdlib.parsers.users.extract_users) – Extract UserSummary objects from a Letterboxd HTML page/fragment.
- [**slugs_for_pronouns**](#lboxdlib.parsers.users.slugs_for_pronouns) – Return slugs for users whose established pronouns include ``pronouns``.
- [**user_from_person_summary**](#lboxdlib.parsers.users.user_from_person_summary) – Parse one ``.person-summary`` block.
- [**users_as_dicts**](#lboxdlib.parsers.users.users_as_dicts) – 

**Attributes:**

- [**MemberSummary**](#lboxdlib.parsers.users.MemberSummary) – 

##### `lboxdlib.parsers.users.MemberSummary`

```python
MemberSummary = UserSummary
```

##### `lboxdlib.parsers.users.UserSummary`

```python
UserSummary(slug, display_name, url=None, avatar_url=None, followers_count=None, following_count=None, followers_url=None, following_url=None, bio=None, location=None, website_url=None, raw_text=None, pronouns=None)
```

Normalized summary for a Letterboxd member/user.

**Functions:**

- [**uses_pronouns**](#lboxdlib.parsers.users.UserSummary.uses_pronouns) – Return whether this user has the requested established pronouns.

**Attributes:**

- [**avatar_url**](#lboxdlib.parsers.users.UserSummary.avatar_url) (<code>[str](#str) | None</code>) – 
- [**bio**](#lboxdlib.parsers.users.UserSummary.bio) (<code>[str](#str) | None</code>) – 
- [**display_name**](#lboxdlib.parsers.users.UserSummary.display_name) (<code>[str](#str) | None</code>) – 
- [**followers_count**](#lboxdlib.parsers.users.UserSummary.followers_count) (<code>[int](#int) | None</code>) – 
- [**followers_url**](#lboxdlib.parsers.users.UserSummary.followers_url) (<code>[str](#str) | None</code>) – 
- [**following_count**](#lboxdlib.parsers.users.UserSummary.following_count) (<code>[int](#int) | None</code>) – 
- [**following_url**](#lboxdlib.parsers.users.UserSummary.following_url) (<code>[str](#str) | None</code>) – 
- [**location**](#lboxdlib.parsers.users.UserSummary.location) (<code>[str](#str) | None</code>) – 
- [**pronouns**](#lboxdlib.parsers.users.UserSummary.pronouns) (<code>[str](#str) | None</code>) – 
- [**raw_text**](#lboxdlib.parsers.users.UserSummary.raw_text) (<code>[str](#str) | None</code>) – 
- [**slug**](#lboxdlib.parsers.users.UserSummary.slug) (<code>[str](#str) | None</code>) – 
- [**url**](#lboxdlib.parsers.users.UserSummary.url) (<code>[str](#str) | None</code>) – 
- [**website_url**](#lboxdlib.parsers.users.UserSummary.website_url) (<code>[str](#str) | None</code>) – 

###### `lboxdlib.parsers.users.UserSummary.avatar_url`

```python
avatar_url: str | None = None
```

###### `lboxdlib.parsers.users.UserSummary.bio`

```python
bio: str | None = None
```

###### `lboxdlib.parsers.users.UserSummary.display_name`

```python
display_name: str | None
```

###### `lboxdlib.parsers.users.UserSummary.followers_count`

```python
followers_count: int | None = None
```

###### `lboxdlib.parsers.users.UserSummary.followers_url`

```python
followers_url: str | None = None
```

###### `lboxdlib.parsers.users.UserSummary.following_count`

```python
following_count: int | None = None
```

###### `lboxdlib.parsers.users.UserSummary.following_url`

```python
following_url: str | None = None
```

###### `lboxdlib.parsers.users.UserSummary.location`

```python
location: str | None = None
```

###### `lboxdlib.parsers.users.UserSummary.pronouns`

```python
pronouns: str | None = None
```

###### `lboxdlib.parsers.users.UserSummary.raw_text`

```python
raw_text: str | None = None
```

###### `lboxdlib.parsers.users.UserSummary.slug`

```python
slug: str | None
```

###### `lboxdlib.parsers.users.UserSummary.url`

```python
url: str | None = None
```

###### `lboxdlib.parsers.users.UserSummary.uses_pronouns`

```python
uses_pronouns(pronouns)
```

Return whether this user has the requested established pronouns.

###### `lboxdlib.parsers.users.UserSummary.website_url`

```python
website_url: str | None = None
```

##### `lboxdlib.parsers.users.extract_member_summaries`

```python
extract_member_summaries(html)
```

Alias used by older fetcher code.

##### `lboxdlib.parsers.users.extract_user_slugs`

```python
extract_user_slugs(html)
```

Return unique member slugs from a Letterboxd page/fragment.

##### `lboxdlib.parsers.users.extract_users`

```python
extract_users(html)
```

Extract UserSummary objects from a Letterboxd HTML page/fragment.

##### `lboxdlib.parsers.users.slugs_for_pronouns`

```python
slugs_for_pronouns(users, pronouns)
```

Return slugs for users whose established pronouns include ``pronouns``.

##### `lboxdlib.parsers.users.user_from_person_summary`

```python
user_from_person_summary(node)
```

Parse one ``.person-summary`` block.

##### `lboxdlib.parsers.users.users_as_dicts`

```python
users_as_dicts(users)
```

### `lboxdlib.pronouns`

Pronoun normalization and conservative Letterboxd activity inference.

**Functions:**

- [**infer_pronouns_from_activity_text**](#lboxdlib.pronouns.infer_pronouns_from_activity_text) – Infer pronouns only from Letterboxd phrases tied to the activity actor.
- [**merge_pronoun_values**](#lboxdlib.pronouns.merge_pronoun_values) – Iterable form of :func:`merge_pronouns`.
- [**merge_pronouns**](#lboxdlib.pronouns.merge_pronouns) – Combine pronoun values without duplicating sets, preserving order.
- [**normalize_pronoun_set**](#lboxdlib.pronouns.normalize_pronoun_set) – Return a stable representation for one pronoun set.
- [**pronoun_sets**](#lboxdlib.pronouns.pronoun_sets) – Split a serialized pronoun value into normalized pronoun sets.
- [**uses_pronouns**](#lboxdlib.pronouns.uses_pronouns) – Return whether ``value`` includes the requested pronoun set.

#### `lboxdlib.pronouns.infer_pronouns_from_activity_text`

```python
infer_pronouns_from_activity_text(text)
```

Infer pronouns only from Letterboxd phrases tied to the activity actor.

General review and comment prose is intentionally ignored. The recognized
templates are ``to her/his/their watchlist`` and
``commented on her/his/their own review``.

#### `lboxdlib.pronouns.merge_pronoun_values`

```python
merge_pronoun_values(values)
```

Iterable form of :func:`merge_pronouns`.

#### `lboxdlib.pronouns.merge_pronouns`

```python
merge_pronouns(*values)
```

Combine pronoun values without duplicating sets, preserving order.

#### `lboxdlib.pronouns.normalize_pronoun_set`

```python
normalize_pronoun_set(value)
```

Return a stable representation for one pronoun set.

#### `lboxdlib.pronouns.pronoun_sets`

```python
pronoun_sets(value)
```

Split a serialized pronoun value into normalized pronoun sets.

#### `lboxdlib.pronouns.uses_pronouns`

```python
uses_pronouns(value, requested)
```

Return whether ``value`` includes the requested pronoun set.

### `lboxdlib.relationships`

Session-backed relationship checks for Letterboxd users.

**Classes:**

- [**RelationshipCheckResult**](#lboxdlib.relationships.RelationshipCheckResult) – 

**Functions:**

- [**resolve_user_slug**](#lboxdlib.relationships.resolve_user_slug) – Resolve a slug from a UserSummary-like object, path, URL, or raw slug.
- [**user_follows**](#lboxdlib.relationships.user_follows) – Return whether ``user`` follows ``target``.
- [**user_follows_signed_in_user**](#lboxdlib.relationships.user_follows_signed_in_user) – Return whether ``user`` follows the signed-in Letterboxd user.
- [**user_follows_slug**](#lboxdlib.relationships.user_follows_slug) – Check whether ``user`` follows ``target_slug`` by scanning following pages.
- [**user_follows_viewer**](#lboxdlib.relationships.user_follows_viewer) – Return whether ``user`` follows the signed-in viewer.

#### `lboxdlib.relationships.RelationshipCheckResult`

```python
RelationshipCheckResult(subject_slug, target_slug, relation, value, pages_scanned, stopped_reason)
```

**Attributes:**

- [**pages_scanned**](#lboxdlib.relationships.RelationshipCheckResult.pages_scanned) (<code>[int](#int)</code>) – 
- [**relation**](#lboxdlib.relationships.RelationshipCheckResult.relation) (<code>[str](#str)</code>) – 
- [**stopped_reason**](#lboxdlib.relationships.RelationshipCheckResult.stopped_reason) (<code>[str](#str)</code>) – 
- [**subject_slug**](#lboxdlib.relationships.RelationshipCheckResult.subject_slug) (<code>[str](#str)</code>) – 
- [**target_slug**](#lboxdlib.relationships.RelationshipCheckResult.target_slug) (<code>[str](#str)</code>) – 
- [**value**](#lboxdlib.relationships.RelationshipCheckResult.value) (<code>[bool](#bool) | None</code>) – 

##### `lboxdlib.relationships.RelationshipCheckResult.pages_scanned`

```python
pages_scanned: int
```

##### `lboxdlib.relationships.RelationshipCheckResult.relation`

```python
relation: str
```

##### `lboxdlib.relationships.RelationshipCheckResult.stopped_reason`

```python
stopped_reason: str
```

##### `lboxdlib.relationships.RelationshipCheckResult.subject_slug`

```python
subject_slug: str
```

##### `lboxdlib.relationships.RelationshipCheckResult.target_slug`

```python
target_slug: str
```

##### `lboxdlib.relationships.RelationshipCheckResult.value`

```python
value: bool | None
```

#### `lboxdlib.relationships.resolve_user_slug`

```python
resolve_user_slug(value)
```

Resolve a slug from a UserSummary-like object, path, URL, or raw slug.

#### `lboxdlib.relationships.user_follows`

```python
user_follows(session, user, target, *, pages=None, verbose=False, retry_attempts=3, retry_backoff_seconds=2.0)
```

Return whether ``user`` follows ``target``.

``user`` and ``target`` may be slugs, profile URLs/paths, or UserSummary-like
objects exposing ``.slug`` and/or ``.url``.

If ``pages`` is None, scan until the end of ``user``'s following pages. If a
positive page limit is reached before finding ``target`` and before reaching
the final page, return None to indicate an unknown result.

#### `lboxdlib.relationships.user_follows_signed_in_user`

```python
user_follows_signed_in_user(session, user, *, pages=None, verbose=False, retry_attempts=3, retry_backoff_seconds=2.0)
```

Return whether ``user`` follows the signed-in Letterboxd user.

This is a clearer public alias for the older ``user_follows_viewer`` helper.

#### `lboxdlib.relationships.user_follows_slug`

```python
user_follows_slug(session, user, target_slug, *, pages_stop=-1, verbose=False, retry_attempts=3, retry_backoff_seconds=2.0)
```

Check whether ``user`` follows ``target_slug`` by scanning following pages.

#### `lboxdlib.relationships.user_follows_viewer`

```python
user_follows_viewer(session, user, *, viewer_slug=None, pages_stop=-1, verbose=False, retry_attempts=3, retry_backoff_seconds=2.0)
```

Return whether ``user`` follows the signed-in viewer.

This scans ``/{user}/following/`` for the signed-in viewer. If ``pages_stop``
is -1, it scans until the end and returns True/False. If a positive page
limit is reached without finding the viewer while a next page still exists,
it returns None because the answer is still unknown.

### `lboxdlib.search`

Letterboxd Search Management Module

Uses an authenticated curl-cffi session to query Letterboxd's autocomplete
film endpoint and cache partial film records.

**Classes:**

- [**AutocompleteDirector**](#lboxdlib.search.AutocompleteDirector) – 
- [**AutocompleteFilm**](#lboxdlib.search.AutocompleteFilm) – Partial film object returned by /s/autocompletefilm.
- [**AutocompleteFilmResponse**](#lboxdlib.search.AutocompleteFilmResponse) – 
- [**SearchManager**](#lboxdlib.search.SearchManager) – Search Letterboxd using autocomplete endpoints.

#### `lboxdlib.search.AutocompleteDirector`

```python
AutocompleteDirector(name)
```

**Functions:**

- [**from_dict**](#lboxdlib.search.AutocompleteDirector.from_dict) – 
- [**to_dict**](#lboxdlib.search.AutocompleteDirector.to_dict) – 

**Attributes:**

- [**name**](#lboxdlib.search.AutocompleteDirector.name) (<code>[str](#str)</code>) – 

##### `lboxdlib.search.AutocompleteDirector.from_dict`

```python
from_dict(data)
```

##### `lboxdlib.search.AutocompleteDirector.name`

```python
name: str
```

##### `lboxdlib.search.AutocompleteDirector.to_dict`

```python
to_dict()
```

#### `lboxdlib.search.AutocompleteFilm`

```python
AutocompleteFilm(lid, uid, name, slug, url, type='film', typeName='film', image125=None, image150=None, image230=None, releaseYear=None, runTime=None, originalName=None, filmlistAction=None, watchlistAction=None, directors=list())
```

Partial film object returned by /s/autocompletefilm.

<details class="identifier-shape-for-this-source" open markdown="1">
<summary>Identifier shape for this source</summary>

- lid is payload["lid"], e.g. "G5v2"
- uid is payload["uid"], e.g. "film:1003092"
- filmId is derived from uid, e.g. "1003092"

</details>

The autocomplete payload also has an "id" field, but for this source that
value is the numeric Letterboxd filmId. It is not stored; filmId is derived
from uid.

**Functions:**

- [**from_dict**](#lboxdlib.search.AutocompleteFilm.from_dict) – 
- [**to_dict**](#lboxdlib.search.AutocompleteFilm.to_dict) – 
- [**to_film_summary**](#lboxdlib.search.AutocompleteFilm.to_film_summary) – Convert this autocomplete result into an incomplete FilmSummary.

**Attributes:**

- [**absolute_url**](#lboxdlib.search.AutocompleteFilm.absolute_url) (<code>[str](#str)</code>) – 
- [**director_names**](#lboxdlib.search.AutocompleteFilm.director_names) (<code>[List](#typing.List)[[str](#str)]</code>) – 
- [**directors**](#lboxdlib.search.AutocompleteFilm.directors) (<code>[List](#typing.List)[[AutocompleteDirector](#lboxdlib.search.AutocompleteDirector)]</code>) – 
- [**display_name**](#lboxdlib.search.AutocompleteFilm.display_name) (<code>[str](#str)</code>) – 
- [**filmId**](#lboxdlib.search.AutocompleteFilm.filmId) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**filmlistAction**](#lboxdlib.search.AutocompleteFilm.filmlistAction) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**image125**](#lboxdlib.search.AutocompleteFilm.image125) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**image150**](#lboxdlib.search.AutocompleteFilm.image150) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**image230**](#lboxdlib.search.AutocompleteFilm.image230) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**lid**](#lboxdlib.search.AutocompleteFilm.lid) (<code>[str](#str)</code>) – 
- [**name**](#lboxdlib.search.AutocompleteFilm.name) (<code>[str](#str)</code>) – 
- [**originalName**](#lboxdlib.search.AutocompleteFilm.originalName) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**releaseYear**](#lboxdlib.search.AutocompleteFilm.releaseYear) (<code>[Optional](#typing.Optional)[[int](#int)]</code>) – 
- [**runTime**](#lboxdlib.search.AutocompleteFilm.runTime) (<code>[Optional](#typing.Optional)[[int](#int)]</code>) – 
- [**slug**](#lboxdlib.search.AutocompleteFilm.slug) (<code>[str](#str)</code>) – 
- [**type**](#lboxdlib.search.AutocompleteFilm.type) (<code>[str](#str)</code>) – 
- [**typeName**](#lboxdlib.search.AutocompleteFilm.typeName) (<code>[str](#str)</code>) – 
- [**uid**](#lboxdlib.search.AutocompleteFilm.uid) (<code>[str](#str)</code>) – 
- [**url**](#lboxdlib.search.AutocompleteFilm.url) (<code>[str](#str)</code>) – 
- [**watchlistAction**](#lboxdlib.search.AutocompleteFilm.watchlistAction) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 

##### `lboxdlib.search.AutocompleteFilm.absolute_url`

```python
absolute_url: str
```

##### `lboxdlib.search.AutocompleteFilm.director_names`

```python
director_names: List[str]
```

##### `lboxdlib.search.AutocompleteFilm.directors`

```python
directors: List[AutocompleteDirector] = field(default_factory=list)
```

##### `lboxdlib.search.AutocompleteFilm.display_name`

```python
display_name: str
```

##### `lboxdlib.search.AutocompleteFilm.filmId`

```python
filmId: Optional[str]
```

##### `lboxdlib.search.AutocompleteFilm.filmlistAction`

```python
filmlistAction: Optional[str] = None
```

##### `lboxdlib.search.AutocompleteFilm.from_dict`

```python
from_dict(data)
```

##### `lboxdlib.search.AutocompleteFilm.image125`

```python
image125: Optional[str] = None
```

##### `lboxdlib.search.AutocompleteFilm.image150`

```python
image150: Optional[str] = None
```

##### `lboxdlib.search.AutocompleteFilm.image230`

```python
image230: Optional[str] = None
```

##### `lboxdlib.search.AutocompleteFilm.lid`

```python
lid: str
```

##### `lboxdlib.search.AutocompleteFilm.name`

```python
name: str
```

##### `lboxdlib.search.AutocompleteFilm.originalName`

```python
originalName: Optional[str] = None
```

##### `lboxdlib.search.AutocompleteFilm.releaseYear`

```python
releaseYear: Optional[int] = None
```

##### `lboxdlib.search.AutocompleteFilm.runTime`

```python
runTime: Optional[int] = None
```

##### `lboxdlib.search.AutocompleteFilm.slug`

```python
slug: str
```

##### `lboxdlib.search.AutocompleteFilm.to_dict`

```python
to_dict()
```

##### `lboxdlib.search.AutocompleteFilm.to_film_summary`

```python
to_film_summary()
```

Convert this autocomplete result into an incomplete FilmSummary.

##### `lboxdlib.search.AutocompleteFilm.type`

```python
type: str = 'film'
```

##### `lboxdlib.search.AutocompleteFilm.typeName`

```python
typeName: str = 'film'
```

##### `lboxdlib.search.AutocompleteFilm.uid`

```python
uid: str
```

##### `lboxdlib.search.AutocompleteFilm.url`

```python
url: str
```

##### `lboxdlib.search.AutocompleteFilm.watchlistAction`

```python
watchlistAction: Optional[str] = None
```

#### `lboxdlib.search.AutocompleteFilmResponse`

```python
AutocompleteFilmResponse(result, data, csrf=None)
```

**Functions:**

- [**from_dict**](#lboxdlib.search.AutocompleteFilmResponse.from_dict) – 
- [**to_dict**](#lboxdlib.search.AutocompleteFilmResponse.to_dict) – 

**Attributes:**

- [**csrf**](#lboxdlib.search.AutocompleteFilmResponse.csrf) (<code>[Optional](#typing.Optional)[[str](#str)]</code>) – 
- [**data**](#lboxdlib.search.AutocompleteFilmResponse.data) (<code>[List](#typing.List)[[AutocompleteFilm](#lboxdlib.search.AutocompleteFilm)]</code>) – 
- [**result**](#lboxdlib.search.AutocompleteFilmResponse.result) (<code>[bool](#bool)</code>) – 

##### `lboxdlib.search.AutocompleteFilmResponse.csrf`

```python
csrf: Optional[str] = None
```

##### `lboxdlib.search.AutocompleteFilmResponse.data`

```python
data: List[AutocompleteFilm]
```

##### `lboxdlib.search.AutocompleteFilmResponse.from_dict`

```python
from_dict(payload)
```

##### `lboxdlib.search.AutocompleteFilmResponse.result`

```python
result: bool
```

##### `lboxdlib.search.AutocompleteFilmResponse.to_dict`

```python
to_dict()
```

#### `lboxdlib.search.SearchManager`

```python
SearchManager(session, cache_path=None)
```

Search Letterboxd using autocomplete endpoints.

The film cache is keyed by film lid, because lid is the useful value for
list mutation commands:

    {"film": "G5v2", "action": "ADD"}

Secondary indexes are maintained for derived filmId, slug, and URL.

**Functions:**

- [**cache_size**](#lboxdlib.search.SearchManager.cache_size) – Return the number of unique cached films.
- [**clear_cache**](#lboxdlib.search.SearchManager.clear_cache) – Clear all in-memory cache indexes.
- [**find_cached_films**](#lboxdlib.search.SearchManager.find_cached_films) – Search the local film cache by name, original name, slug, year, director,
- [**get_film**](#lboxdlib.search.SearchManager.get_film) – Fetch a cached film by lid, filmId, slug, relative URL, absolute URL,
- [**get_film_summary**](#lboxdlib.search.SearchManager.get_film_summary) – Fetch a cached film and return it as an incomplete FilmSummary.
- [**get_lid**](#lboxdlib.search.SearchManager.get_lid) – Return the cached film lid needed by ADD commands.
- [**load_cache**](#lboxdlib.search.SearchManager.load_cache) – Load the film autocomplete cache from disk.
- [**resolve_lids**](#lboxdlib.search.SearchManager.resolve_lids) – Resolve multiple cached identifiers to film lids.
- [**save_cache**](#lboxdlib.search.SearchManager.save_cache) – Save the film autocomplete cache to disk as JSON.
- [**search_film_summaries**](#lboxdlib.search.SearchManager.search_film_summaries) – Search films and return incomplete FilmSummary records.
- [**search_films**](#lboxdlib.search.SearchManager.search_films) – Search films using Letterboxd's autocompletefilm endpoint.

**Attributes:**

- [**cache_path**](#lboxdlib.search.SearchManager.cache_path) – 
- [**films_by_filmId**](#lboxdlib.search.SearchManager.films_by_filmId) (<code>[Dict](#typing.Dict)[[str](#str), [AutocompleteFilm](#lboxdlib.search.AutocompleteFilm)]</code>) – 
- [**films_by_lid**](#lboxdlib.search.SearchManager.films_by_lid) (<code>[Dict](#typing.Dict)[[str](#str), [AutocompleteFilm](#lboxdlib.search.AutocompleteFilm)]</code>) – 
- [**films_by_slug**](#lboxdlib.search.SearchManager.films_by_slug) (<code>[Dict](#typing.Dict)[[str](#str), [AutocompleteFilm](#lboxdlib.search.AutocompleteFilm)]</code>) – 
- [**films_by_url**](#lboxdlib.search.SearchManager.films_by_url) (<code>[Dict](#typing.Dict)[[str](#str), [AutocompleteFilm](#lboxdlib.search.AutocompleteFilm)]</code>) – 
- [**session**](#lboxdlib.search.SearchManager.session) – 

##### `lboxdlib.search.SearchManager.cache_path`

```python
cache_path = Path(cache_path) if cache_path else None
```

##### `lboxdlib.search.SearchManager.cache_size`

```python
cache_size()
```

Return the number of unique cached films.

##### `lboxdlib.search.SearchManager.clear_cache`

```python
clear_cache()
```

Clear all in-memory cache indexes.

##### `lboxdlib.search.SearchManager.films_by_filmId`

```python
films_by_filmId: Dict[str, AutocompleteFilm] = {}
```

##### `lboxdlib.search.SearchManager.films_by_lid`

```python
films_by_lid: Dict[str, AutocompleteFilm] = {}
```

##### `lboxdlib.search.SearchManager.films_by_slug`

```python
films_by_slug: Dict[str, AutocompleteFilm] = {}
```

##### `lboxdlib.search.SearchManager.films_by_url`

```python
films_by_url: Dict[str, AutocompleteFilm] = {}
```

##### `lboxdlib.search.SearchManager.find_cached_films`

```python
find_cached_films(query)
```

Search the local film cache by name, original name, slug, year, director,
derived filmId, uid, lid, or URL.

This does not hit Letterboxd.

##### `lboxdlib.search.SearchManager.get_film`

```python
get_film(identifier)
```

Fetch a cached film by lid, filmId, slug, relative URL, absolute URL,
or uid.

##### `lboxdlib.search.SearchManager.get_film_summary`

```python
get_film_summary(identifier)
```

Fetch a cached film and return it as an incomplete FilmSummary.

##### `lboxdlib.search.SearchManager.get_lid`

```python
get_lid(identifier)
```

Return the cached film lid needed by ADD commands.

##### `lboxdlib.search.SearchManager.load_cache`

```python
load_cache(path=None)
```

Load the film autocomplete cache from disk.

##### `lboxdlib.search.SearchManager.resolve_lids`

```python
resolve_lids(identifiers)
```

Resolve multiple cached identifiers to film lids.

Raises if any identifier cannot be resolved from cache.

##### `lboxdlib.search.SearchManager.save_cache`

```python
save_cache(path=None)
```

Save the film autocomplete cache to disk as JSON.

##### `lboxdlib.search.SearchManager.search_film_summaries`

```python
search_film_summaries(query, *, limit=100, adult=True, use_cache=True)
```

Search films and return incomplete FilmSummary records.

##### `lboxdlib.search.SearchManager.search_films`

```python
search_films(query, *, limit=100, adult=True, use_cache=True)
```

Search films using Letterboxd's autocompletefilm endpoint.

Endpoint observed:

    GET /s/autocompletefilm?q=test&limit=100&timestamp=...&adult=true

Returns a list of AutocompleteFilm records and caches them.

##### `lboxdlib.search.SearchManager.session`

```python
session = session
```

### `lboxdlib.selectors`

Read-only selection, filtering, and URL transformation helpers.

**Modules:**

- [**filter_sort**](#lboxdlib.selectors.filter_sort) – 
- [**rated_viewings**](#lboxdlib.selectors.rated_viewings) – Select Letterboxd rated viewing rows by star rating.

**Classes:**

- [**BrowseTransform**](#lboxdlib.selectors.BrowseTransform) – Path-level and query-level transforms to apply to a Letterboxd URL.
- [**FilmFilter**](#lboxdlib.selectors.FilmFilter) – 
- [**FilmSort**](#lboxdlib.selectors.FilmSort) – 
- [**LetterboxdUrlKind**](#lboxdlib.selectors.LetterboxdUrlKind) – 
- [**ListViewMode**](#lboxdlib.selectors.ListViewMode) – 
- [**ParsedLetterboxdUrl**](#lboxdlib.selectors.ParsedLetterboxdUrl) – 
- [**PosterGridSize**](#lboxdlib.selectors.PosterGridSize) – 
- [**RatedReviewSelection**](#lboxdlib.selectors.RatedReviewSelection) – Normalized selected review/diary viewing row.
- [**RatingFilter**](#lboxdlib.selectors.RatingFilter) – Inclusive rating filter for Letterboxd star ratings.
- [**RatingSelectionResult**](#lboxdlib.selectors.RatingSelectionResult) – 
- [**TagTrust**](#lboxdlib.selectors.TagTrust) – 

**Functions:**

- [**film_filter_cookie_value**](#lboxdlib.selectors.film_filter_cookie_value) – Cookie form:
- [**film_filter_query_value**](#lboxdlib.selectors.film_filter_query_value) – Query form:
- [**find_recent_highly_rated_by_friends**](#lboxdlib.selectors.find_recent_highly_rated_by_friends) – Convenience wrapper for the main use case: recent high-rated activity.
- [**parse_letterboxd_url**](#lboxdlib.selectors.parse_letterboxd_url) – 
- [**select_exact_star_reviews**](#lboxdlib.selectors.select_exact_star_reviews) – Convenience wrapper for one exact star rating.
- [**select_rated_reviews**](#lboxdlib.selectors.select_rated_reviews) – Fetch review-like rows from an activity or review URL and filter by rating.
- [**select_rated_viewings**](#lboxdlib.selectors.select_rated_viewings) – Fetch review and diary/rated-viewing rows and return those in a rating range.
- [**select_rating_range**](#lboxdlib.selectors.select_rating_range) – Convenience name for inclusive rating-range discovery.
- [**select_star_range_reviews**](#lboxdlib.selectors.select_star_range_reviews) – Convenience wrapper for an inclusive rating range.
- [**transform_letterboxd_url**](#lboxdlib.selectors.transform_letterboxd_url) – 

**Attributes:**

- [**RatedViewingSelection**](#lboxdlib.selectors.RatedViewingSelection) – 

#### `lboxdlib.selectors.BrowseTransform`

```python
BrowseTransform(sort=None, with_role=None, with_slug=None, theme=None, tag_slug=None, tag_username=None, allow_global_tag_transform=False, trusted_tag_usernames=set(), genres_include=list(), genres_exclude=list(), decade=None, country=None, language=None, service=None, service_exclude=False, size=PosterGridSize.DEFAULT, list_view=ListViewMode.GRID, film_filters=list(), write_filters_query=True)
```

Path-level and query-level transforms to apply to a Letterboxd URL.

Search URLs are intentionally ignored.

<details class="important-model" open markdown="1">
<summary>Important model</summary>

- with/{role}/{slug}/ is a single entity slot.
  actor/director/studio/etc. should not be treated as repeatable predicates.
- genre is repeatable/additive through its slug value:
  genre/animation+horror/
  genre/animation-horror/
  genre/-horror/not/
- service negation uses:
  not/on/{service}/
  but not/on/no-services/ is refused.
- theme is a films-only base route:
  /films/theme/{theme}/by/name/
- tags are their own bases:
  /tag/{tag}/                  global/noisy
  /{username}/tag/{tag}/        user-scoped/trustable
- detail/ is list-only.
- size/large/ is presentation-only.

</details>

**Attributes:**

- [**allow_global_tag_transform**](#lboxdlib.selectors.BrowseTransform.allow_global_tag_transform) (<code>[bool](#bool)</code>) – 
- [**country**](#lboxdlib.selectors.BrowseTransform.country) (<code>[str](#str) | None</code>) – 
- [**decade**](#lboxdlib.selectors.BrowseTransform.decade) (<code>[str](#str) | None</code>) – 
- [**film_filters**](#lboxdlib.selectors.BrowseTransform.film_filters) (<code>[list](#list)[[FilmFilter](#lboxdlib.selectors.filter_sort.FilmFilter)]</code>) – 
- [**genres_exclude**](#lboxdlib.selectors.BrowseTransform.genres_exclude) (<code>[list](#list)[[str](#str)]</code>) – 
- [**genres_include**](#lboxdlib.selectors.BrowseTransform.genres_include) (<code>[list](#list)[[str](#str)]</code>) – 
- [**language**](#lboxdlib.selectors.BrowseTransform.language) (<code>[str](#str) | None</code>) – 
- [**list_view**](#lboxdlib.selectors.BrowseTransform.list_view) (<code>[ListViewMode](#lboxdlib.selectors.filter_sort.ListViewMode)</code>) – 
- [**service**](#lboxdlib.selectors.BrowseTransform.service) (<code>[str](#str) | None</code>) – 
- [**service_exclude**](#lboxdlib.selectors.BrowseTransform.service_exclude) (<code>[bool](#bool)</code>) – 
- [**size**](#lboxdlib.selectors.BrowseTransform.size) (<code>[PosterGridSize](#lboxdlib.selectors.filter_sort.PosterGridSize)</code>) – 
- [**sort**](#lboxdlib.selectors.BrowseTransform.sort) (<code>[FilmSort](#lboxdlib.selectors.filter_sort.FilmSort) | None</code>) – 
- [**tag_slug**](#lboxdlib.selectors.BrowseTransform.tag_slug) (<code>[str](#str) | None</code>) – 
- [**tag_username**](#lboxdlib.selectors.BrowseTransform.tag_username) (<code>[str](#str) | None</code>) – 
- [**theme**](#lboxdlib.selectors.BrowseTransform.theme) (<code>[str](#str) | None</code>) – 
- [**trusted_tag_usernames**](#lboxdlib.selectors.BrowseTransform.trusted_tag_usernames) (<code>[set](#set)[[str](#str)]</code>) – 
- [**with_role**](#lboxdlib.selectors.BrowseTransform.with_role) (<code>[str](#str) | None</code>) – 
- [**with_slug**](#lboxdlib.selectors.BrowseTransform.with_slug) (<code>[str](#str) | None</code>) – 
- [**write_filters_query**](#lboxdlib.selectors.BrowseTransform.write_filters_query) (<code>[bool](#bool)</code>) – 

##### `lboxdlib.selectors.BrowseTransform.allow_global_tag_transform`

```python
allow_global_tag_transform: bool = False
```

##### `lboxdlib.selectors.BrowseTransform.country`

```python
country: str | None = None
```

##### `lboxdlib.selectors.BrowseTransform.decade`

```python
decade: str | None = None
```

##### `lboxdlib.selectors.BrowseTransform.film_filters`

```python
film_filters: list[FilmFilter] = field(default_factory=list)
```

##### `lboxdlib.selectors.BrowseTransform.genres_exclude`

```python
genres_exclude: list[str] = field(default_factory=list)
```

##### `lboxdlib.selectors.BrowseTransform.genres_include`

```python
genres_include: list[str] = field(default_factory=list)
```

##### `lboxdlib.selectors.BrowseTransform.language`

```python
language: str | None = None
```

##### `lboxdlib.selectors.BrowseTransform.list_view`

```python
list_view: ListViewMode = ListViewMode.GRID
```

##### `lboxdlib.selectors.BrowseTransform.service`

```python
service: str | None = None
```

##### `lboxdlib.selectors.BrowseTransform.service_exclude`

```python
service_exclude: bool = False
```

##### `lboxdlib.selectors.BrowseTransform.size`

```python
size: PosterGridSize = PosterGridSize.DEFAULT
```

##### `lboxdlib.selectors.BrowseTransform.sort`

```python
sort: FilmSort | None = None
```

##### `lboxdlib.selectors.BrowseTransform.tag_slug`

```python
tag_slug: str | None = None
```

##### `lboxdlib.selectors.BrowseTransform.tag_username`

```python
tag_username: str | None = None
```

##### `lboxdlib.selectors.BrowseTransform.theme`

```python
theme: str | None = None
```

##### `lboxdlib.selectors.BrowseTransform.trusted_tag_usernames`

```python
trusted_tag_usernames: set[str] = field(default_factory=set)
```

##### `lboxdlib.selectors.BrowseTransform.with_role`

```python
with_role: str | None = None
```

##### `lboxdlib.selectors.BrowseTransform.with_slug`

```python
with_slug: str | None = None
```

##### `lboxdlib.selectors.BrowseTransform.write_filters_query`

```python
write_filters_query: bool = True
```

#### `lboxdlib.selectors.FilmFilter`

Bases: <code>[StrEnum](#enum.StrEnum)</code>

**Attributes:**

- [**HIDE_DOCUMENTARIES**](#lboxdlib.selectors.FilmFilter.HIDE_DOCUMENTARIES) – 
- [**HIDE_LIKED**](#lboxdlib.selectors.FilmFilter.HIDE_LIKED) – 
- [**HIDE_LOGGED**](#lboxdlib.selectors.FilmFilter.HIDE_LOGGED) – 
- [**HIDE_OWNED**](#lboxdlib.selectors.FilmFilter.HIDE_OWNED) – 
- [**HIDE_RATED**](#lboxdlib.selectors.FilmFilter.HIDE_RATED) – 
- [**HIDE_REVIEWED**](#lboxdlib.selectors.FilmFilter.HIDE_REVIEWED) – 
- [**HIDE_SHORTS**](#lboxdlib.selectors.FilmFilter.HIDE_SHORTS) – 
- [**HIDE_TV**](#lboxdlib.selectors.FilmFilter.HIDE_TV) – 
- [**HIDE_UNRELEASED**](#lboxdlib.selectors.FilmFilter.HIDE_UNRELEASED) – 
- [**HIDE_WATCHED**](#lboxdlib.selectors.FilmFilter.HIDE_WATCHED) – 
- [**HIDE_WATCHLIST**](#lboxdlib.selectors.FilmFilter.HIDE_WATCHLIST) – 
- [**SHOW_LIKED**](#lboxdlib.selectors.FilmFilter.SHOW_LIKED) – 
- [**SHOW_LOGGED**](#lboxdlib.selectors.FilmFilter.SHOW_LOGGED) – 
- [**SHOW_OWNED**](#lboxdlib.selectors.FilmFilter.SHOW_OWNED) – 
- [**SHOW_RATED**](#lboxdlib.selectors.FilmFilter.SHOW_RATED) – 
- [**SHOW_REVIEWED**](#lboxdlib.selectors.FilmFilter.SHOW_REVIEWED) – 
- [**SHOW_SHORTS**](#lboxdlib.selectors.FilmFilter.SHOW_SHORTS) – 
- [**SHOW_TV**](#lboxdlib.selectors.FilmFilter.SHOW_TV) – 
- [**SHOW_WATCHED**](#lboxdlib.selectors.FilmFilter.SHOW_WATCHED) – 
- [**SHOW_WATCHLIST**](#lboxdlib.selectors.FilmFilter.SHOW_WATCHLIST) – 

##### `lboxdlib.selectors.FilmFilter.HIDE_DOCUMENTARIES`

```python
HIDE_DOCUMENTARIES = 'hide-documentaries'
```

##### `lboxdlib.selectors.FilmFilter.HIDE_LIKED`

```python
HIDE_LIKED = 'hide-liked'
```

##### `lboxdlib.selectors.FilmFilter.HIDE_LOGGED`

```python
HIDE_LOGGED = 'hide-logged'
```

##### `lboxdlib.selectors.FilmFilter.HIDE_OWNED`

```python
HIDE_OWNED = 'hide-owned'
```

##### `lboxdlib.selectors.FilmFilter.HIDE_RATED`

```python
HIDE_RATED = 'hide-rated'
```

##### `lboxdlib.selectors.FilmFilter.HIDE_REVIEWED`

```python
HIDE_REVIEWED = 'hide-reviewed'
```

##### `lboxdlib.selectors.FilmFilter.HIDE_SHORTS`

```python
HIDE_SHORTS = 'hide-shorts'
```

##### `lboxdlib.selectors.FilmFilter.HIDE_TV`

```python
HIDE_TV = 'hide-tv'
```

##### `lboxdlib.selectors.FilmFilter.HIDE_UNRELEASED`

```python
HIDE_UNRELEASED = 'hide-unreleased'
```

##### `lboxdlib.selectors.FilmFilter.HIDE_WATCHED`

```python
HIDE_WATCHED = 'hide-watched'
```

##### `lboxdlib.selectors.FilmFilter.HIDE_WATCHLIST`

```python
HIDE_WATCHLIST = 'hide-watchlist'
```

##### `lboxdlib.selectors.FilmFilter.SHOW_LIKED`

```python
SHOW_LIKED = 'show-liked'
```

##### `lboxdlib.selectors.FilmFilter.SHOW_LOGGED`

```python
SHOW_LOGGED = 'show-logged'
```

##### `lboxdlib.selectors.FilmFilter.SHOW_OWNED`

```python
SHOW_OWNED = 'show-owned'
```

##### `lboxdlib.selectors.FilmFilter.SHOW_RATED`

```python
SHOW_RATED = 'show-rated'
```

##### `lboxdlib.selectors.FilmFilter.SHOW_REVIEWED`

```python
SHOW_REVIEWED = 'show-reviewed'
```

##### `lboxdlib.selectors.FilmFilter.SHOW_SHORTS`

```python
SHOW_SHORTS = 'show-shorts'
```

##### `lboxdlib.selectors.FilmFilter.SHOW_TV`

```python
SHOW_TV = 'show-tv'
```

##### `lboxdlib.selectors.FilmFilter.SHOW_WATCHED`

```python
SHOW_WATCHED = 'show-watched'
```

##### `lboxdlib.selectors.FilmFilter.SHOW_WATCHLIST`

```python
SHOW_WATCHLIST = 'show-watchlist'
```

#### `lboxdlib.selectors.FilmSort`

Bases: <code>[StrEnum](#enum.StrEnum)</code>

**Attributes:**

- [**LONGEST**](#lboxdlib.selectors.FilmSort.LONGEST) – 
- [**NAME**](#lboxdlib.selectors.FilmSort.NAME) – 
- [**POPULAR_ALL_TIME**](#lboxdlib.selectors.FilmSort.POPULAR_ALL_TIME) – 
- [**POPULAR_THIS_MONTH**](#lboxdlib.selectors.FilmSort.POPULAR_THIS_MONTH) – 
- [**POPULAR_THIS_WEEK**](#lboxdlib.selectors.FilmSort.POPULAR_THIS_WEEK) – 
- [**POPULAR_THIS_YEAR**](#lboxdlib.selectors.FilmSort.POPULAR_THIS_YEAR) – 
- [**RATING_HIGHEST**](#lboxdlib.selectors.FilmSort.RATING_HIGHEST) – 
- [**RATING_LOWEST**](#lboxdlib.selectors.FilmSort.RATING_LOWEST) – 
- [**RELEASE_EARLIEST**](#lboxdlib.selectors.FilmSort.RELEASE_EARLIEST) – 
- [**RELEASE_NEWEST**](#lboxdlib.selectors.FilmSort.RELEASE_NEWEST) – 
- [**SHORTEST**](#lboxdlib.selectors.FilmSort.SHORTEST) – 
- [**YOUR_INTEREST_LIKED**](#lboxdlib.selectors.FilmSort.YOUR_INTEREST_LIKED) – 
- [**YOUR_INTEREST_RELATED**](#lboxdlib.selectors.FilmSort.YOUR_INTEREST_RELATED) – 
- [**YOUR_RATING_HIGHEST**](#lboxdlib.selectors.FilmSort.YOUR_RATING_HIGHEST) – 
- [**YOUR_RATING_LOWEST**](#lboxdlib.selectors.FilmSort.YOUR_RATING_LOWEST) – 

##### `lboxdlib.selectors.FilmSort.LONGEST`

```python
LONGEST = 'longest'
```

##### `lboxdlib.selectors.FilmSort.NAME`

```python
NAME = 'name'
```

##### `lboxdlib.selectors.FilmSort.POPULAR_ALL_TIME`

```python
POPULAR_ALL_TIME = 'popular'
```

##### `lboxdlib.selectors.FilmSort.POPULAR_THIS_MONTH`

```python
POPULAR_THIS_MONTH = 'popular-this-month'
```

##### `lboxdlib.selectors.FilmSort.POPULAR_THIS_WEEK`

```python
POPULAR_THIS_WEEK = 'popular-this-week'
```

##### `lboxdlib.selectors.FilmSort.POPULAR_THIS_YEAR`

```python
POPULAR_THIS_YEAR = 'popular-this-year'
```

##### `lboxdlib.selectors.FilmSort.RATING_HIGHEST`

```python
RATING_HIGHEST = 'rating'
```

##### `lboxdlib.selectors.FilmSort.RATING_LOWEST`

```python
RATING_LOWEST = 'rating-lowest'
```

##### `lboxdlib.selectors.FilmSort.RELEASE_EARLIEST`

```python
RELEASE_EARLIEST = 'release-earliest'
```

##### `lboxdlib.selectors.FilmSort.RELEASE_NEWEST`

```python
RELEASE_NEWEST = 'release'
```

##### `lboxdlib.selectors.FilmSort.SHORTEST`

```python
SHORTEST = 'shortest'
```

##### `lboxdlib.selectors.FilmSort.YOUR_INTEREST_LIKED`

```python
YOUR_INTEREST_LIKED = 'your-interest-liked'
```

##### `lboxdlib.selectors.FilmSort.YOUR_INTEREST_RELATED`

```python
YOUR_INTEREST_RELATED = 'your-interest-related'
```

##### `lboxdlib.selectors.FilmSort.YOUR_RATING_HIGHEST`

```python
YOUR_RATING_HIGHEST = 'your-rating'
```

##### `lboxdlib.selectors.FilmSort.YOUR_RATING_LOWEST`

```python
YOUR_RATING_LOWEST = 'your-rating-lowest'
```

#### `lboxdlib.selectors.LetterboxdUrlKind`

Bases: <code>[StrEnum](#enum.StrEnum)</code>

**Attributes:**

- [**FILMS**](#lboxdlib.selectors.LetterboxdUrlKind.FILMS) – 
- [**GLOBAL_TAG**](#lboxdlib.selectors.LetterboxdUrlKind.GLOBAL_TAG) – 
- [**LIST**](#lboxdlib.selectors.LetterboxdUrlKind.LIST) – 
- [**OTHER**](#lboxdlib.selectors.LetterboxdUrlKind.OTHER) – 
- [**SEARCH**](#lboxdlib.selectors.LetterboxdUrlKind.SEARCH) – 
- [**USER_TAG**](#lboxdlib.selectors.LetterboxdUrlKind.USER_TAG) – 

##### `lboxdlib.selectors.LetterboxdUrlKind.FILMS`

```python
FILMS = 'films'
```

##### `lboxdlib.selectors.LetterboxdUrlKind.GLOBAL_TAG`

```python
GLOBAL_TAG = 'global_tag'
```

##### `lboxdlib.selectors.LetterboxdUrlKind.LIST`

```python
LIST = 'list'
```

##### `lboxdlib.selectors.LetterboxdUrlKind.OTHER`

```python
OTHER = 'other'
```

##### `lboxdlib.selectors.LetterboxdUrlKind.SEARCH`

```python
SEARCH = 'search'
```

##### `lboxdlib.selectors.LetterboxdUrlKind.USER_TAG`

```python
USER_TAG = 'user_tag'
```

#### `lboxdlib.selectors.ListViewMode`

Bases: <code>[StrEnum](#enum.StrEnum)</code>

**Attributes:**

- [**DETAIL**](#lboxdlib.selectors.ListViewMode.DETAIL) – 
- [**GRID**](#lboxdlib.selectors.ListViewMode.GRID) – 

##### `lboxdlib.selectors.ListViewMode.DETAIL`

```python
DETAIL = 'detail'
```

##### `lboxdlib.selectors.ListViewMode.GRID`

```python
GRID = 'grid'
```

#### `lboxdlib.selectors.ParsedLetterboxdUrl`

```python
ParsedLetterboxdUrl(original_url, scheme, netloc, segments, query)
```

**Functions:**

- [**tag_trust**](#lboxdlib.selectors.ParsedLetterboxdUrl.tag_trust) – 

**Attributes:**

- [**is_films**](#lboxdlib.selectors.ParsedLetterboxdUrl.is_films) (<code>[bool](#bool)</code>) – 
- [**is_list**](#lboxdlib.selectors.ParsedLetterboxdUrl.is_list) (<code>[bool](#bool)</code>) – 
- [**is_search**](#lboxdlib.selectors.ParsedLetterboxdUrl.is_search) (<code>[bool](#bool)</code>) – 
- [**is_tag**](#lboxdlib.selectors.ParsedLetterboxdUrl.is_tag) (<code>[bool](#bool)</code>) – 
- [**kind**](#lboxdlib.selectors.ParsedLetterboxdUrl.kind) (<code>[LetterboxdUrlKind](#lboxdlib.selectors.filter_sort.LetterboxdUrlKind)</code>) – 
- [**netloc**](#lboxdlib.selectors.ParsedLetterboxdUrl.netloc) (<code>[str](#str)</code>) – 
- [**original_url**](#lboxdlib.selectors.ParsedLetterboxdUrl.original_url) (<code>[str](#str)</code>) – 
- [**query**](#lboxdlib.selectors.ParsedLetterboxdUrl.query) (<code>[dict](#dict)[[str](#str), [str](#str) | None]</code>) – 
- [**scheme**](#lboxdlib.selectors.ParsedLetterboxdUrl.scheme) (<code>[str](#str)</code>) – 
- [**segments**](#lboxdlib.selectors.ParsedLetterboxdUrl.segments) (<code>[list](#list)[[str](#str)]</code>) – 
- [**tag_slug**](#lboxdlib.selectors.ParsedLetterboxdUrl.tag_slug) (<code>[str](#str) | None</code>) – 
- [**tag_username**](#lboxdlib.selectors.ParsedLetterboxdUrl.tag_username) (<code>[str](#str) | None</code>) – 

##### `lboxdlib.selectors.ParsedLetterboxdUrl.is_films`

```python
is_films: bool
```

##### `lboxdlib.selectors.ParsedLetterboxdUrl.is_list`

```python
is_list: bool
```

##### `lboxdlib.selectors.ParsedLetterboxdUrl.is_search`

```python
is_search: bool
```

##### `lboxdlib.selectors.ParsedLetterboxdUrl.is_tag`

```python
is_tag: bool
```

##### `lboxdlib.selectors.ParsedLetterboxdUrl.kind`

```python
kind: LetterboxdUrlKind
```

##### `lboxdlib.selectors.ParsedLetterboxdUrl.netloc`

```python
netloc: str
```

##### `lboxdlib.selectors.ParsedLetterboxdUrl.original_url`

```python
original_url: str
```

##### `lboxdlib.selectors.ParsedLetterboxdUrl.query`

```python
query: dict[str, str | None]
```

##### `lboxdlib.selectors.ParsedLetterboxdUrl.scheme`

```python
scheme: str
```

##### `lboxdlib.selectors.ParsedLetterboxdUrl.segments`

```python
segments: list[str]
```

##### `lboxdlib.selectors.ParsedLetterboxdUrl.tag_slug`

```python
tag_slug: str | None
```

##### `lboxdlib.selectors.ParsedLetterboxdUrl.tag_trust`

```python
tag_trust(trusted_usernames=None)
```

##### `lboxdlib.selectors.ParsedLetterboxdUrl.tag_username`

```python
tag_username: str | None
```

#### `lboxdlib.selectors.PosterGridSize`

Bases: <code>[StrEnum](#enum.StrEnum)</code>

**Attributes:**

- [**DEFAULT**](#lboxdlib.selectors.PosterGridSize.DEFAULT) – 
- [**LARGE**](#lboxdlib.selectors.PosterGridSize.LARGE) – 

##### `lboxdlib.selectors.PosterGridSize.DEFAULT`

```python
DEFAULT = 'default'
```

##### `lboxdlib.selectors.PosterGridSize.LARGE`

```python
LARGE = 'large'
```

#### `lboxdlib.selectors.RatedReviewSelection`

```python
RatedReviewSelection(source, source_url, owner=None, owner_display_name=None, film_slug=None, film_name=None, film_year=None, film_lid=None, film_uid=None, rating=None, rating_text=None, review_url=None, diary_url=None, reviews_url=None, viewing_uid=None, viewing_id=None, review_lid=None, date=None, activity_id=None, viewing_action=None, review_text=None, full_text_url=None, liked_film=None, likes_count=None, likes_url=None, comments_count=None, comments_url=None, raw_type=None)
```

Normalized selected review/diary viewing row.

**Functions:**

- [**to_dict**](#lboxdlib.selectors.RatedReviewSelection.to_dict) – 

**Attributes:**

- [**absolute_diary_url**](#lboxdlib.selectors.RatedReviewSelection.absolute_diary_url) (<code>[str](#str) | None</code>) – 
- [**absolute_review_url**](#lboxdlib.selectors.RatedReviewSelection.absolute_review_url) (<code>[str](#str) | None</code>) – 
- [**activity_id**](#lboxdlib.selectors.RatedReviewSelection.activity_id) (<code>[str](#str) | None</code>) – 
- [**best_url**](#lboxdlib.selectors.RatedReviewSelection.best_url) (<code>[str](#str) | None</code>) – 
- [**comments_count**](#lboxdlib.selectors.RatedReviewSelection.comments_count) (<code>[int](#int) | None</code>) – 
- [**comments_url**](#lboxdlib.selectors.RatedReviewSelection.comments_url) (<code>[str](#str) | None</code>) – 
- [**date**](#lboxdlib.selectors.RatedReviewSelection.date) (<code>[str](#str) | None</code>) – 
- [**diary_url**](#lboxdlib.selectors.RatedReviewSelection.diary_url) (<code>[str](#str) | None</code>) – 
- [**film_lid**](#lboxdlib.selectors.RatedReviewSelection.film_lid) (<code>[str](#str) | None</code>) – 
- [**film_name**](#lboxdlib.selectors.RatedReviewSelection.film_name) (<code>[str](#str) | None</code>) – 
- [**film_slug**](#lboxdlib.selectors.RatedReviewSelection.film_slug) (<code>[str](#str) | None</code>) – 
- [**film_uid**](#lboxdlib.selectors.RatedReviewSelection.film_uid) (<code>[str](#str) | None</code>) – 
- [**film_year**](#lboxdlib.selectors.RatedReviewSelection.film_year) (<code>[int](#int) | None</code>) – 
- [**full_text_url**](#lboxdlib.selectors.RatedReviewSelection.full_text_url) (<code>[str](#str) | None</code>) – 
- [**has_written_review**](#lboxdlib.selectors.RatedReviewSelection.has_written_review) (<code>[bool](#bool)</code>) – 
- [**is_diary_like_entry**](#lboxdlib.selectors.RatedReviewSelection.is_diary_like_entry) (<code>[bool](#bool)</code>) – Best-effort flag: a rated viewing with no parsed written review text.
- [**liked_film**](#lboxdlib.selectors.RatedReviewSelection.liked_film) (<code>[bool](#bool) | None</code>) – 
- [**likes_count**](#lboxdlib.selectors.RatedReviewSelection.likes_count) (<code>[int](#int) | None</code>) – 
- [**likes_url**](#lboxdlib.selectors.RatedReviewSelection.likes_url) (<code>[str](#str) | None</code>) – 
- [**owner**](#lboxdlib.selectors.RatedReviewSelection.owner) (<code>[str](#str) | None</code>) – 
- [**owner_display_name**](#lboxdlib.selectors.RatedReviewSelection.owner_display_name) (<code>[str](#str) | None</code>) – 
- [**rating**](#lboxdlib.selectors.RatedReviewSelection.rating) (<code>[float](#float) | None</code>) – 
- [**rating_text**](#lboxdlib.selectors.RatedReviewSelection.rating_text) (<code>[str](#str) | None</code>) – 
- [**raw_type**](#lboxdlib.selectors.RatedReviewSelection.raw_type) (<code>[str](#str) | None</code>) – 
- [**review_lid**](#lboxdlib.selectors.RatedReviewSelection.review_lid) (<code>[str](#str) | None</code>) – 
- [**review_text**](#lboxdlib.selectors.RatedReviewSelection.review_text) (<code>[str](#str) | None</code>) – 
- [**review_url**](#lboxdlib.selectors.RatedReviewSelection.review_url) (<code>[str](#str) | None</code>) – 
- [**reviews_url**](#lboxdlib.selectors.RatedReviewSelection.reviews_url) (<code>[str](#str) | None</code>) – 
- [**source**](#lboxdlib.selectors.RatedReviewSelection.source) (<code>[SourceKind](#lboxdlib.selectors.rated_viewings.SourceKind)</code>) – 
- [**source_url**](#lboxdlib.selectors.RatedReviewSelection.source_url) (<code>[str](#str)</code>) – 
- [**viewing_action**](#lboxdlib.selectors.RatedReviewSelection.viewing_action) (<code>[str](#str) | None</code>) – 
- [**viewing_id**](#lboxdlib.selectors.RatedReviewSelection.viewing_id) (<code>[int](#int) | None</code>) – 
- [**viewing_uid**](#lboxdlib.selectors.RatedReviewSelection.viewing_uid) (<code>[str](#str) | None</code>) – 

##### `lboxdlib.selectors.RatedReviewSelection.absolute_diary_url`

```python
absolute_diary_url: str | None
```

##### `lboxdlib.selectors.RatedReviewSelection.absolute_review_url`

```python
absolute_review_url: str | None
```

##### `lboxdlib.selectors.RatedReviewSelection.activity_id`

```python
activity_id: str | None = None
```

##### `lboxdlib.selectors.RatedReviewSelection.best_url`

```python
best_url: str | None
```

##### `lboxdlib.selectors.RatedReviewSelection.comments_count`

```python
comments_count: int | None = None
```

##### `lboxdlib.selectors.RatedReviewSelection.comments_url`

```python
comments_url: str | None = None
```

##### `lboxdlib.selectors.RatedReviewSelection.date`

```python
date: str | None = None
```

##### `lboxdlib.selectors.RatedReviewSelection.diary_url`

```python
diary_url: str | None = None
```

##### `lboxdlib.selectors.RatedReviewSelection.film_lid`

```python
film_lid: str | None = None
```

##### `lboxdlib.selectors.RatedReviewSelection.film_name`

```python
film_name: str | None = None
```

##### `lboxdlib.selectors.RatedReviewSelection.film_slug`

```python
film_slug: str | None = None
```

##### `lboxdlib.selectors.RatedReviewSelection.film_uid`

```python
film_uid: str | None = None
```

##### `lboxdlib.selectors.RatedReviewSelection.film_year`

```python
film_year: int | None = None
```

##### `lboxdlib.selectors.RatedReviewSelection.full_text_url`

```python
full_text_url: str | None = None
```

##### `lboxdlib.selectors.RatedReviewSelection.has_written_review`

```python
has_written_review: bool
```

##### `lboxdlib.selectors.RatedReviewSelection.is_diary_like_entry`

```python
is_diary_like_entry: bool
```

Best-effort flag: a rated viewing with no parsed written review text.

##### `lboxdlib.selectors.RatedReviewSelection.liked_film`

```python
liked_film: bool | None = None
```

##### `lboxdlib.selectors.RatedReviewSelection.likes_count`

```python
likes_count: int | None = None
```

##### `lboxdlib.selectors.RatedReviewSelection.likes_url`

```python
likes_url: str | None = None
```

##### `lboxdlib.selectors.RatedReviewSelection.owner`

```python
owner: str | None = None
```

##### `lboxdlib.selectors.RatedReviewSelection.owner_display_name`

```python
owner_display_name: str | None = None
```

##### `lboxdlib.selectors.RatedReviewSelection.rating`

```python
rating: float | None = None
```

##### `lboxdlib.selectors.RatedReviewSelection.rating_text`

```python
rating_text: str | None = None
```

##### `lboxdlib.selectors.RatedReviewSelection.raw_type`

```python
raw_type: str | None = None
```

##### `lboxdlib.selectors.RatedReviewSelection.review_lid`

```python
review_lid: str | None = None
```

##### `lboxdlib.selectors.RatedReviewSelection.review_text`

```python
review_text: str | None = None
```

##### `lboxdlib.selectors.RatedReviewSelection.review_url`

```python
review_url: str | None = None
```

##### `lboxdlib.selectors.RatedReviewSelection.reviews_url`

```python
reviews_url: str | None = None
```

##### `lboxdlib.selectors.RatedReviewSelection.source`

```python
source: SourceKind
```

##### `lboxdlib.selectors.RatedReviewSelection.source_url`

```python
source_url: str
```

##### `lboxdlib.selectors.RatedReviewSelection.to_dict`

```python
to_dict()
```

##### `lboxdlib.selectors.RatedReviewSelection.viewing_action`

```python
viewing_action: str | None = None
```

##### `lboxdlib.selectors.RatedReviewSelection.viewing_id`

```python
viewing_id: int | None = None
```

##### `lboxdlib.selectors.RatedReviewSelection.viewing_uid`

```python
viewing_uid: str | None = None
```

#### `lboxdlib.selectors.RatedViewingSelection`

```python
RatedViewingSelection = RatedReviewSelection
```

#### `lboxdlib.selectors.RatingFilter`

```python
RatingFilter(rating=None, ratings=None, min_rating=None, max_rating=None, include_unrated=False)
```

Inclusive rating filter for Letterboxd star ratings.

**Functions:**

- [**matches**](#lboxdlib.selectors.RatingFilter.matches) – 

**Attributes:**

- [**include_unrated**](#lboxdlib.selectors.RatingFilter.include_unrated) (<code>[bool](#bool)</code>) – 
- [**max_rating**](#lboxdlib.selectors.RatingFilter.max_rating) (<code>[float](#float) | None</code>) – 
- [**min_rating**](#lboxdlib.selectors.RatingFilter.min_rating) (<code>[float](#float) | None</code>) – 
- [**rating**](#lboxdlib.selectors.RatingFilter.rating) (<code>[float](#float) | None</code>) – 
- [**ratings**](#lboxdlib.selectors.RatingFilter.ratings) (<code>[set](#set)[[float](#float)] | None</code>) – 

##### `lboxdlib.selectors.RatingFilter.include_unrated`

```python
include_unrated: bool = False
```

##### `lboxdlib.selectors.RatingFilter.matches`

```python
matches(value)
```

##### `lboxdlib.selectors.RatingFilter.max_rating`

```python
max_rating: float | None = None
```

##### `lboxdlib.selectors.RatingFilter.min_rating`

```python
min_rating: float | None = None
```

##### `lboxdlib.selectors.RatingFilter.rating`

```python
rating: float | None = None
```

##### `lboxdlib.selectors.RatingFilter.ratings`

```python
ratings: set[float] | None = None
```

#### `lboxdlib.selectors.RatingSelectionResult`

```python
RatingSelectionResult(url, source, start_page, stop_page, filter, total_seen=0, total_matched=0, items=list())
```

**Functions:**

- [**sorted_by_rating**](#lboxdlib.selectors.RatingSelectionResult.sorted_by_rating) – 
- [**to_dict**](#lboxdlib.selectors.RatingSelectionResult.to_dict) – 
- [**to_json**](#lboxdlib.selectors.RatingSelectionResult.to_json) – 
- [**write_csv**](#lboxdlib.selectors.RatingSelectionResult.write_csv) – 

**Attributes:**

- [**filter**](#lboxdlib.selectors.RatingSelectionResult.filter) (<code>[RatingFilter](#lboxdlib.selectors.rated_viewings.RatingFilter)</code>) – 
- [**items**](#lboxdlib.selectors.RatingSelectionResult.items) (<code>[list](#list)[[RatedReviewSelection](#lboxdlib.selectors.rated_viewings.RatedReviewSelection)]</code>) – 
- [**source**](#lboxdlib.selectors.RatingSelectionResult.source) (<code>[SourceKind](#lboxdlib.selectors.rated_viewings.SourceKind)</code>) – 
- [**start_page**](#lboxdlib.selectors.RatingSelectionResult.start_page) (<code>[int](#int)</code>) – 
- [**stop_page**](#lboxdlib.selectors.RatingSelectionResult.stop_page) (<code>[int](#int) | None</code>) – 
- [**total_matched**](#lboxdlib.selectors.RatingSelectionResult.total_matched) (<code>[int](#int)</code>) – 
- [**total_seen**](#lboxdlib.selectors.RatingSelectionResult.total_seen) (<code>[int](#int)</code>) – 
- [**url**](#lboxdlib.selectors.RatingSelectionResult.url) (<code>[str](#str)</code>) – 

##### `lboxdlib.selectors.RatingSelectionResult.filter`

```python
filter: RatingFilter
```

##### `lboxdlib.selectors.RatingSelectionResult.items`

```python
items: list[RatedReviewSelection] = field(default_factory=list)
```

##### `lboxdlib.selectors.RatingSelectionResult.sorted_by_rating`

```python
sorted_by_rating(*, reverse=True)
```

##### `lboxdlib.selectors.RatingSelectionResult.source`

```python
source: SourceKind
```

##### `lboxdlib.selectors.RatingSelectionResult.start_page`

```python
start_page: int
```

##### `lboxdlib.selectors.RatingSelectionResult.stop_page`

```python
stop_page: int | None
```

##### `lboxdlib.selectors.RatingSelectionResult.to_dict`

```python
to_dict()
```

##### `lboxdlib.selectors.RatingSelectionResult.to_json`

```python
to_json(*, indent=2)
```

##### `lboxdlib.selectors.RatingSelectionResult.total_matched`

```python
total_matched: int = 0
```

##### `lboxdlib.selectors.RatingSelectionResult.total_seen`

```python
total_seen: int = 0
```

##### `lboxdlib.selectors.RatingSelectionResult.url`

```python
url: str
```

##### `lboxdlib.selectors.RatingSelectionResult.write_csv`

```python
write_csv(path)
```

#### `lboxdlib.selectors.TagTrust`

Bases: <code>[StrEnum](#enum.StrEnum)</code>

**Attributes:**

- [**GLOBAL**](#lboxdlib.selectors.TagTrust.GLOBAL) – 
- [**TRUSTED_USER_SCOPED**](#lboxdlib.selectors.TagTrust.TRUSTED_USER_SCOPED) – 
- [**USER_SCOPED**](#lboxdlib.selectors.TagTrust.USER_SCOPED) – 

##### `lboxdlib.selectors.TagTrust.GLOBAL`

```python
GLOBAL = 'global'
```

##### `lboxdlib.selectors.TagTrust.TRUSTED_USER_SCOPED`

```python
TRUSTED_USER_SCOPED = 'trusted_user_scoped'
```

##### `lboxdlib.selectors.TagTrust.USER_SCOPED`

```python
USER_SCOPED = 'user_scoped'
```

#### `lboxdlib.selectors.film_filter_cookie_value`

```python
film_filter_cookie_value(filters)
```

Cookie form:

  filmFilter=show-shorts%20hide-watched

#### `lboxdlib.selectors.film_filter_query_value`

```python
film_filter_query_value(filters)
```

Query form:

  ?filters=show-shorts+hide-watched

#### `lboxdlib.selectors.filter_sort`

**Classes:**

- [**BrowseTransform**](#lboxdlib.selectors.filter_sort.BrowseTransform) – Path-level and query-level transforms to apply to a Letterboxd URL.
- [**FilmFilter**](#lboxdlib.selectors.filter_sort.FilmFilter) – 
- [**FilmSort**](#lboxdlib.selectors.filter_sort.FilmSort) – 
- [**LetterboxdUrlKind**](#lboxdlib.selectors.filter_sort.LetterboxdUrlKind) – 
- [**ListViewMode**](#lboxdlib.selectors.filter_sort.ListViewMode) – 
- [**ParsedLetterboxdUrl**](#lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl) – 
- [**PosterGridSize**](#lboxdlib.selectors.filter_sort.PosterGridSize) – 
- [**TagTrust**](#lboxdlib.selectors.filter_sort.TagTrust) – 

**Functions:**

- [**build_url**](#lboxdlib.selectors.filter_sort.build_url) – Build a Letterboxd URL.
- [**film_filter_cookie_value**](#lboxdlib.selectors.filter_sort.film_filter_cookie_value) – Cookie form:
- [**film_filter_query_value**](#lboxdlib.selectors.filter_sort.film_filter_query_value) – Query form:
- [**parse_letterboxd_url**](#lboxdlib.selectors.filter_sort.parse_letterboxd_url) – 
- [**transform_letterboxd_url**](#lboxdlib.selectors.filter_sort.transform_letterboxd_url) – 

**Attributes:**

- [**FILM_SORT_SEGMENTS**](#lboxdlib.selectors.filter_sort.FILM_SORT_SEGMENTS) (<code>[dict](#dict)[[FilmSort](#lboxdlib.selectors.filter_sort.FilmSort), [list](#list)[[str](#str)]]</code>) – 
- [**FILTER_CONFLICT_GROUPS**](#lboxdlib.selectors.filter_sort.FILTER_CONFLICT_GROUPS) – 
- [**KNOWN_SORT_PREFIXES**](#lboxdlib.selectors.filter_sort.KNOWN_SORT_PREFIXES) – 
- [**LETTERBOXD_HOSTS**](#lboxdlib.selectors.filter_sort.LETTERBOXD_HOSTS) – 

##### `lboxdlib.selectors.filter_sort.BrowseTransform`

```python
BrowseTransform(sort=None, with_role=None, with_slug=None, theme=None, tag_slug=None, tag_username=None, allow_global_tag_transform=False, trusted_tag_usernames=set(), genres_include=list(), genres_exclude=list(), decade=None, country=None, language=None, service=None, service_exclude=False, size=PosterGridSize.DEFAULT, list_view=ListViewMode.GRID, film_filters=list(), write_filters_query=True)
```

Path-level and query-level transforms to apply to a Letterboxd URL.

Search URLs are intentionally ignored.

<details class="important-model" open markdown="1">
<summary>Important model</summary>

- with/{role}/{slug}/ is a single entity slot.
  actor/director/studio/etc. should not be treated as repeatable predicates.
- genre is repeatable/additive through its slug value:
  genre/animation+horror/
  genre/animation-horror/
  genre/-horror/not/
- service negation uses:
  not/on/{service}/
  but not/on/no-services/ is refused.
- theme is a films-only base route:
  /films/theme/{theme}/by/name/
- tags are their own bases:
  /tag/{tag}/                  global/noisy
  /{username}/tag/{tag}/        user-scoped/trustable
- detail/ is list-only.
- size/large/ is presentation-only.

</details>

**Attributes:**

- [**allow_global_tag_transform**](#lboxdlib.selectors.filter_sort.BrowseTransform.allow_global_tag_transform) (<code>[bool](#bool)</code>) – 
- [**country**](#lboxdlib.selectors.filter_sort.BrowseTransform.country) (<code>[str](#str) | None</code>) – 
- [**decade**](#lboxdlib.selectors.filter_sort.BrowseTransform.decade) (<code>[str](#str) | None</code>) – 
- [**film_filters**](#lboxdlib.selectors.filter_sort.BrowseTransform.film_filters) (<code>[list](#list)[[FilmFilter](#lboxdlib.selectors.filter_sort.FilmFilter)]</code>) – 
- [**genres_exclude**](#lboxdlib.selectors.filter_sort.BrowseTransform.genres_exclude) (<code>[list](#list)[[str](#str)]</code>) – 
- [**genres_include**](#lboxdlib.selectors.filter_sort.BrowseTransform.genres_include) (<code>[list](#list)[[str](#str)]</code>) – 
- [**language**](#lboxdlib.selectors.filter_sort.BrowseTransform.language) (<code>[str](#str) | None</code>) – 
- [**list_view**](#lboxdlib.selectors.filter_sort.BrowseTransform.list_view) (<code>[ListViewMode](#lboxdlib.selectors.filter_sort.ListViewMode)</code>) – 
- [**service**](#lboxdlib.selectors.filter_sort.BrowseTransform.service) (<code>[str](#str) | None</code>) – 
- [**service_exclude**](#lboxdlib.selectors.filter_sort.BrowseTransform.service_exclude) (<code>[bool](#bool)</code>) – 
- [**size**](#lboxdlib.selectors.filter_sort.BrowseTransform.size) (<code>[PosterGridSize](#lboxdlib.selectors.filter_sort.PosterGridSize)</code>) – 
- [**sort**](#lboxdlib.selectors.filter_sort.BrowseTransform.sort) (<code>[FilmSort](#lboxdlib.selectors.filter_sort.FilmSort) | None</code>) – 
- [**tag_slug**](#lboxdlib.selectors.filter_sort.BrowseTransform.tag_slug) (<code>[str](#str) | None</code>) – 
- [**tag_username**](#lboxdlib.selectors.filter_sort.BrowseTransform.tag_username) (<code>[str](#str) | None</code>) – 
- [**theme**](#lboxdlib.selectors.filter_sort.BrowseTransform.theme) (<code>[str](#str) | None</code>) – 
- [**trusted_tag_usernames**](#lboxdlib.selectors.filter_sort.BrowseTransform.trusted_tag_usernames) (<code>[set](#set)[[str](#str)]</code>) – 
- [**with_role**](#lboxdlib.selectors.filter_sort.BrowseTransform.with_role) (<code>[str](#str) | None</code>) – 
- [**with_slug**](#lboxdlib.selectors.filter_sort.BrowseTransform.with_slug) (<code>[str](#str) | None</code>) – 
- [**write_filters_query**](#lboxdlib.selectors.filter_sort.BrowseTransform.write_filters_query) (<code>[bool](#bool)</code>) – 

###### `lboxdlib.selectors.filter_sort.BrowseTransform.allow_global_tag_transform`

```python
allow_global_tag_transform: bool = False
```

###### `lboxdlib.selectors.filter_sort.BrowseTransform.country`

```python
country: str | None = None
```

###### `lboxdlib.selectors.filter_sort.BrowseTransform.decade`

```python
decade: str | None = None
```

###### `lboxdlib.selectors.filter_sort.BrowseTransform.film_filters`

```python
film_filters: list[FilmFilter] = field(default_factory=list)
```

###### `lboxdlib.selectors.filter_sort.BrowseTransform.genres_exclude`

```python
genres_exclude: list[str] = field(default_factory=list)
```

###### `lboxdlib.selectors.filter_sort.BrowseTransform.genres_include`

```python
genres_include: list[str] = field(default_factory=list)
```

###### `lboxdlib.selectors.filter_sort.BrowseTransform.language`

```python
language: str | None = None
```

###### `lboxdlib.selectors.filter_sort.BrowseTransform.list_view`

```python
list_view: ListViewMode = ListViewMode.GRID
```

###### `lboxdlib.selectors.filter_sort.BrowseTransform.service`

```python
service: str | None = None
```

###### `lboxdlib.selectors.filter_sort.BrowseTransform.service_exclude`

```python
service_exclude: bool = False
```

###### `lboxdlib.selectors.filter_sort.BrowseTransform.size`

```python
size: PosterGridSize = PosterGridSize.DEFAULT
```

###### `lboxdlib.selectors.filter_sort.BrowseTransform.sort`

```python
sort: FilmSort | None = None
```

###### `lboxdlib.selectors.filter_sort.BrowseTransform.tag_slug`

```python
tag_slug: str | None = None
```

###### `lboxdlib.selectors.filter_sort.BrowseTransform.tag_username`

```python
tag_username: str | None = None
```

###### `lboxdlib.selectors.filter_sort.BrowseTransform.theme`

```python
theme: str | None = None
```

###### `lboxdlib.selectors.filter_sort.BrowseTransform.trusted_tag_usernames`

```python
trusted_tag_usernames: set[str] = field(default_factory=set)
```

###### `lboxdlib.selectors.filter_sort.BrowseTransform.with_role`

```python
with_role: str | None = None
```

###### `lboxdlib.selectors.filter_sort.BrowseTransform.with_slug`

```python
with_slug: str | None = None
```

###### `lboxdlib.selectors.filter_sort.BrowseTransform.write_filters_query`

```python
write_filters_query: bool = True
```

##### `lboxdlib.selectors.filter_sort.FILM_SORT_SEGMENTS`

```python
FILM_SORT_SEGMENTS: dict[FilmSort, list[str]] = {FilmSort.NAME: ['by', 'name'], FilmSort.RELEASE_NEWEST: ['by', 'release'], FilmSort.RELEASE_EARLIEST: ['by', 'release-earliest'], FilmSort.RATING_HIGHEST: ['by', 'rating'], FilmSort.RATING_LOWEST: ['by', 'rating-lowest'], FilmSort.YOUR_RATING_HIGHEST: ['by', 'your-rating'], FilmSort.YOUR_RATING_LOWEST: ['by', 'your-rating-lowest'], FilmSort.YOUR_INTEREST_LIKED: ['by', 'your-interest-liked'], FilmSort.YOUR_INTEREST_RELATED: ['by', 'your-interest-related'], FilmSort.SHORTEST: ['by', 'shortest'], FilmSort.LONGEST: ['by', 'longest'], FilmSort.POPULAR_ALL_TIME: ['popular'], FilmSort.POPULAR_THIS_WEEK: ['popular', 'this', 'week'], FilmSort.POPULAR_THIS_MONTH: ['popular', 'this', 'month'], FilmSort.POPULAR_THIS_YEAR: ['popular', 'this', 'year']}
```

##### `lboxdlib.selectors.filter_sort.FILTER_CONFLICT_GROUPS`

```python
FILTER_CONFLICT_GROUPS = [{FilmFilter.SHOW_WATCHED, FilmFilter.HIDE_WATCHED}, {FilmFilter.SHOW_LIKED, FilmFilter.HIDE_LIKED}, {FilmFilter.SHOW_RATED, FilmFilter.HIDE_RATED}, {FilmFilter.SHOW_LOGGED, FilmFilter.HIDE_LOGGED}, {FilmFilter.SHOW_REVIEWED, FilmFilter.HIDE_REVIEWED}, {FilmFilter.SHOW_WATCHLIST, FilmFilter.HIDE_WATCHLIST}, {FilmFilter.SHOW_OWNED, FilmFilter.HIDE_OWNED}, {FilmFilter.SHOW_SHORTS, FilmFilter.HIDE_SHORTS}, {FilmFilter.SHOW_TV, FilmFilter.HIDE_TV}]
```

##### `lboxdlib.selectors.filter_sort.FilmFilter`

Bases: <code>[StrEnum](#enum.StrEnum)</code>

**Attributes:**

- [**HIDE_DOCUMENTARIES**](#lboxdlib.selectors.filter_sort.FilmFilter.HIDE_DOCUMENTARIES) – 
- [**HIDE_LIKED**](#lboxdlib.selectors.filter_sort.FilmFilter.HIDE_LIKED) – 
- [**HIDE_LOGGED**](#lboxdlib.selectors.filter_sort.FilmFilter.HIDE_LOGGED) – 
- [**HIDE_OWNED**](#lboxdlib.selectors.filter_sort.FilmFilter.HIDE_OWNED) – 
- [**HIDE_RATED**](#lboxdlib.selectors.filter_sort.FilmFilter.HIDE_RATED) – 
- [**HIDE_REVIEWED**](#lboxdlib.selectors.filter_sort.FilmFilter.HIDE_REVIEWED) – 
- [**HIDE_SHORTS**](#lboxdlib.selectors.filter_sort.FilmFilter.HIDE_SHORTS) – 
- [**HIDE_TV**](#lboxdlib.selectors.filter_sort.FilmFilter.HIDE_TV) – 
- [**HIDE_UNRELEASED**](#lboxdlib.selectors.filter_sort.FilmFilter.HIDE_UNRELEASED) – 
- [**HIDE_WATCHED**](#lboxdlib.selectors.filter_sort.FilmFilter.HIDE_WATCHED) – 
- [**HIDE_WATCHLIST**](#lboxdlib.selectors.filter_sort.FilmFilter.HIDE_WATCHLIST) – 
- [**SHOW_LIKED**](#lboxdlib.selectors.filter_sort.FilmFilter.SHOW_LIKED) – 
- [**SHOW_LOGGED**](#lboxdlib.selectors.filter_sort.FilmFilter.SHOW_LOGGED) – 
- [**SHOW_OWNED**](#lboxdlib.selectors.filter_sort.FilmFilter.SHOW_OWNED) – 
- [**SHOW_RATED**](#lboxdlib.selectors.filter_sort.FilmFilter.SHOW_RATED) – 
- [**SHOW_REVIEWED**](#lboxdlib.selectors.filter_sort.FilmFilter.SHOW_REVIEWED) – 
- [**SHOW_SHORTS**](#lboxdlib.selectors.filter_sort.FilmFilter.SHOW_SHORTS) – 
- [**SHOW_TV**](#lboxdlib.selectors.filter_sort.FilmFilter.SHOW_TV) – 
- [**SHOW_WATCHED**](#lboxdlib.selectors.filter_sort.FilmFilter.SHOW_WATCHED) – 
- [**SHOW_WATCHLIST**](#lboxdlib.selectors.filter_sort.FilmFilter.SHOW_WATCHLIST) – 

###### `lboxdlib.selectors.filter_sort.FilmFilter.HIDE_DOCUMENTARIES`

```python
HIDE_DOCUMENTARIES = 'hide-documentaries'
```

###### `lboxdlib.selectors.filter_sort.FilmFilter.HIDE_LIKED`

```python
HIDE_LIKED = 'hide-liked'
```

###### `lboxdlib.selectors.filter_sort.FilmFilter.HIDE_LOGGED`

```python
HIDE_LOGGED = 'hide-logged'
```

###### `lboxdlib.selectors.filter_sort.FilmFilter.HIDE_OWNED`

```python
HIDE_OWNED = 'hide-owned'
```

###### `lboxdlib.selectors.filter_sort.FilmFilter.HIDE_RATED`

```python
HIDE_RATED = 'hide-rated'
```

###### `lboxdlib.selectors.filter_sort.FilmFilter.HIDE_REVIEWED`

```python
HIDE_REVIEWED = 'hide-reviewed'
```

###### `lboxdlib.selectors.filter_sort.FilmFilter.HIDE_SHORTS`

```python
HIDE_SHORTS = 'hide-shorts'
```

###### `lboxdlib.selectors.filter_sort.FilmFilter.HIDE_TV`

```python
HIDE_TV = 'hide-tv'
```

###### `lboxdlib.selectors.filter_sort.FilmFilter.HIDE_UNRELEASED`

```python
HIDE_UNRELEASED = 'hide-unreleased'
```

###### `lboxdlib.selectors.filter_sort.FilmFilter.HIDE_WATCHED`

```python
HIDE_WATCHED = 'hide-watched'
```

###### `lboxdlib.selectors.filter_sort.FilmFilter.HIDE_WATCHLIST`

```python
HIDE_WATCHLIST = 'hide-watchlist'
```

###### `lboxdlib.selectors.filter_sort.FilmFilter.SHOW_LIKED`

```python
SHOW_LIKED = 'show-liked'
```

###### `lboxdlib.selectors.filter_sort.FilmFilter.SHOW_LOGGED`

```python
SHOW_LOGGED = 'show-logged'
```

###### `lboxdlib.selectors.filter_sort.FilmFilter.SHOW_OWNED`

```python
SHOW_OWNED = 'show-owned'
```

###### `lboxdlib.selectors.filter_sort.FilmFilter.SHOW_RATED`

```python
SHOW_RATED = 'show-rated'
```

###### `lboxdlib.selectors.filter_sort.FilmFilter.SHOW_REVIEWED`

```python
SHOW_REVIEWED = 'show-reviewed'
```

###### `lboxdlib.selectors.filter_sort.FilmFilter.SHOW_SHORTS`

```python
SHOW_SHORTS = 'show-shorts'
```

###### `lboxdlib.selectors.filter_sort.FilmFilter.SHOW_TV`

```python
SHOW_TV = 'show-tv'
```

###### `lboxdlib.selectors.filter_sort.FilmFilter.SHOW_WATCHED`

```python
SHOW_WATCHED = 'show-watched'
```

###### `lboxdlib.selectors.filter_sort.FilmFilter.SHOW_WATCHLIST`

```python
SHOW_WATCHLIST = 'show-watchlist'
```

##### `lboxdlib.selectors.filter_sort.FilmSort`

Bases: <code>[StrEnum](#enum.StrEnum)</code>

**Attributes:**

- [**LONGEST**](#lboxdlib.selectors.filter_sort.FilmSort.LONGEST) – 
- [**NAME**](#lboxdlib.selectors.filter_sort.FilmSort.NAME) – 
- [**POPULAR_ALL_TIME**](#lboxdlib.selectors.filter_sort.FilmSort.POPULAR_ALL_TIME) – 
- [**POPULAR_THIS_MONTH**](#lboxdlib.selectors.filter_sort.FilmSort.POPULAR_THIS_MONTH) – 
- [**POPULAR_THIS_WEEK**](#lboxdlib.selectors.filter_sort.FilmSort.POPULAR_THIS_WEEK) – 
- [**POPULAR_THIS_YEAR**](#lboxdlib.selectors.filter_sort.FilmSort.POPULAR_THIS_YEAR) – 
- [**RATING_HIGHEST**](#lboxdlib.selectors.filter_sort.FilmSort.RATING_HIGHEST) – 
- [**RATING_LOWEST**](#lboxdlib.selectors.filter_sort.FilmSort.RATING_LOWEST) – 
- [**RELEASE_EARLIEST**](#lboxdlib.selectors.filter_sort.FilmSort.RELEASE_EARLIEST) – 
- [**RELEASE_NEWEST**](#lboxdlib.selectors.filter_sort.FilmSort.RELEASE_NEWEST) – 
- [**SHORTEST**](#lboxdlib.selectors.filter_sort.FilmSort.SHORTEST) – 
- [**YOUR_INTEREST_LIKED**](#lboxdlib.selectors.filter_sort.FilmSort.YOUR_INTEREST_LIKED) – 
- [**YOUR_INTEREST_RELATED**](#lboxdlib.selectors.filter_sort.FilmSort.YOUR_INTEREST_RELATED) – 
- [**YOUR_RATING_HIGHEST**](#lboxdlib.selectors.filter_sort.FilmSort.YOUR_RATING_HIGHEST) – 
- [**YOUR_RATING_LOWEST**](#lboxdlib.selectors.filter_sort.FilmSort.YOUR_RATING_LOWEST) – 

###### `lboxdlib.selectors.filter_sort.FilmSort.LONGEST`

```python
LONGEST = 'longest'
```

###### `lboxdlib.selectors.filter_sort.FilmSort.NAME`

```python
NAME = 'name'
```

###### `lboxdlib.selectors.filter_sort.FilmSort.POPULAR_ALL_TIME`

```python
POPULAR_ALL_TIME = 'popular'
```

###### `lboxdlib.selectors.filter_sort.FilmSort.POPULAR_THIS_MONTH`

```python
POPULAR_THIS_MONTH = 'popular-this-month'
```

###### `lboxdlib.selectors.filter_sort.FilmSort.POPULAR_THIS_WEEK`

```python
POPULAR_THIS_WEEK = 'popular-this-week'
```

###### `lboxdlib.selectors.filter_sort.FilmSort.POPULAR_THIS_YEAR`

```python
POPULAR_THIS_YEAR = 'popular-this-year'
```

###### `lboxdlib.selectors.filter_sort.FilmSort.RATING_HIGHEST`

```python
RATING_HIGHEST = 'rating'
```

###### `lboxdlib.selectors.filter_sort.FilmSort.RATING_LOWEST`

```python
RATING_LOWEST = 'rating-lowest'
```

###### `lboxdlib.selectors.filter_sort.FilmSort.RELEASE_EARLIEST`

```python
RELEASE_EARLIEST = 'release-earliest'
```

###### `lboxdlib.selectors.filter_sort.FilmSort.RELEASE_NEWEST`

```python
RELEASE_NEWEST = 'release'
```

###### `lboxdlib.selectors.filter_sort.FilmSort.SHORTEST`

```python
SHORTEST = 'shortest'
```

###### `lboxdlib.selectors.filter_sort.FilmSort.YOUR_INTEREST_LIKED`

```python
YOUR_INTEREST_LIKED = 'your-interest-liked'
```

###### `lboxdlib.selectors.filter_sort.FilmSort.YOUR_INTEREST_RELATED`

```python
YOUR_INTEREST_RELATED = 'your-interest-related'
```

###### `lboxdlib.selectors.filter_sort.FilmSort.YOUR_RATING_HIGHEST`

```python
YOUR_RATING_HIGHEST = 'your-rating'
```

###### `lboxdlib.selectors.filter_sort.FilmSort.YOUR_RATING_LOWEST`

```python
YOUR_RATING_LOWEST = 'your-rating-lowest'
```

##### `lboxdlib.selectors.filter_sort.KNOWN_SORT_PREFIXES`

```python
KNOWN_SORT_PREFIXES = [['popular', 'this', 'week'], ['popular', 'this', 'month'], ['popular', 'this', 'year'], ['popular'], ['by', 'your-interest-related'], ['by', 'your-interest-liked'], ['by', 'your-rating-lowest'], ['by', 'your-rating'], ['by', 'release-earliest'], ['by', 'release'], ['by', 'rating-lowest'], ['by', 'rating'], ['by', 'shortest'], ['by', 'longest'], ['by', 'name']]
```

##### `lboxdlib.selectors.filter_sort.LETTERBOXD_HOSTS`

```python
LETTERBOXD_HOSTS = {'letterboxd.com', 'www.letterboxd.com'}
```

##### `lboxdlib.selectors.filter_sort.LetterboxdUrlKind`

Bases: <code>[StrEnum](#enum.StrEnum)</code>

**Attributes:**

- [**FILMS**](#lboxdlib.selectors.filter_sort.LetterboxdUrlKind.FILMS) – 
- [**GLOBAL_TAG**](#lboxdlib.selectors.filter_sort.LetterboxdUrlKind.GLOBAL_TAG) – 
- [**LIST**](#lboxdlib.selectors.filter_sort.LetterboxdUrlKind.LIST) – 
- [**OTHER**](#lboxdlib.selectors.filter_sort.LetterboxdUrlKind.OTHER) – 
- [**SEARCH**](#lboxdlib.selectors.filter_sort.LetterboxdUrlKind.SEARCH) – 
- [**USER_TAG**](#lboxdlib.selectors.filter_sort.LetterboxdUrlKind.USER_TAG) – 

###### `lboxdlib.selectors.filter_sort.LetterboxdUrlKind.FILMS`

```python
FILMS = 'films'
```

###### `lboxdlib.selectors.filter_sort.LetterboxdUrlKind.GLOBAL_TAG`

```python
GLOBAL_TAG = 'global_tag'
```

###### `lboxdlib.selectors.filter_sort.LetterboxdUrlKind.LIST`

```python
LIST = 'list'
```

###### `lboxdlib.selectors.filter_sort.LetterboxdUrlKind.OTHER`

```python
OTHER = 'other'
```

###### `lboxdlib.selectors.filter_sort.LetterboxdUrlKind.SEARCH`

```python
SEARCH = 'search'
```

###### `lboxdlib.selectors.filter_sort.LetterboxdUrlKind.USER_TAG`

```python
USER_TAG = 'user_tag'
```

##### `lboxdlib.selectors.filter_sort.ListViewMode`

Bases: <code>[StrEnum](#enum.StrEnum)</code>

**Attributes:**

- [**DETAIL**](#lboxdlib.selectors.filter_sort.ListViewMode.DETAIL) – 
- [**GRID**](#lboxdlib.selectors.filter_sort.ListViewMode.GRID) – 

###### `lboxdlib.selectors.filter_sort.ListViewMode.DETAIL`

```python
DETAIL = 'detail'
```

###### `lboxdlib.selectors.filter_sort.ListViewMode.GRID`

```python
GRID = 'grid'
```

##### `lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl`

```python
ParsedLetterboxdUrl(original_url, scheme, netloc, segments, query)
```

**Functions:**

- [**tag_trust**](#lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl.tag_trust) – 

**Attributes:**

- [**is_films**](#lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl.is_films) (<code>[bool](#bool)</code>) – 
- [**is_list**](#lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl.is_list) (<code>[bool](#bool)</code>) – 
- [**is_search**](#lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl.is_search) (<code>[bool](#bool)</code>) – 
- [**is_tag**](#lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl.is_tag) (<code>[bool](#bool)</code>) – 
- [**kind**](#lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl.kind) (<code>[LetterboxdUrlKind](#lboxdlib.selectors.filter_sort.LetterboxdUrlKind)</code>) – 
- [**netloc**](#lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl.netloc) (<code>[str](#str)</code>) – 
- [**original_url**](#lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl.original_url) (<code>[str](#str)</code>) – 
- [**query**](#lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl.query) (<code>[dict](#dict)[[str](#str), [str](#str) | None]</code>) – 
- [**scheme**](#lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl.scheme) (<code>[str](#str)</code>) – 
- [**segments**](#lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl.segments) (<code>[list](#list)[[str](#str)]</code>) – 
- [**tag_slug**](#lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl.tag_slug) (<code>[str](#str) | None</code>) – 
- [**tag_username**](#lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl.tag_username) (<code>[str](#str) | None</code>) – 

###### `lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl.is_films`

```python
is_films: bool
```

###### `lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl.is_list`

```python
is_list: bool
```

###### `lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl.is_search`

```python
is_search: bool
```

###### `lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl.is_tag`

```python
is_tag: bool
```

###### `lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl.kind`

```python
kind: LetterboxdUrlKind
```

###### `lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl.netloc`

```python
netloc: str
```

###### `lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl.original_url`

```python
original_url: str
```

###### `lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl.query`

```python
query: dict[str, str | None]
```

###### `lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl.scheme`

```python
scheme: str
```

###### `lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl.segments`

```python
segments: list[str]
```

###### `lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl.tag_slug`

```python
tag_slug: str | None
```

###### `lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl.tag_trust`

```python
tag_trust(trusted_usernames=None)
```

###### `lboxdlib.selectors.filter_sort.ParsedLetterboxdUrl.tag_username`

```python
tag_username: str | None
```

##### `lboxdlib.selectors.filter_sort.PosterGridSize`

Bases: <code>[StrEnum](#enum.StrEnum)</code>

**Attributes:**

- [**DEFAULT**](#lboxdlib.selectors.filter_sort.PosterGridSize.DEFAULT) – 
- [**LARGE**](#lboxdlib.selectors.filter_sort.PosterGridSize.LARGE) – 

###### `lboxdlib.selectors.filter_sort.PosterGridSize.DEFAULT`

```python
DEFAULT = 'default'
```

###### `lboxdlib.selectors.filter_sort.PosterGridSize.LARGE`

```python
LARGE = 'large'
```

##### `lboxdlib.selectors.filter_sort.TagTrust`

Bases: <code>[StrEnum](#enum.StrEnum)</code>

**Attributes:**

- [**GLOBAL**](#lboxdlib.selectors.filter_sort.TagTrust.GLOBAL) – 
- [**TRUSTED_USER_SCOPED**](#lboxdlib.selectors.filter_sort.TagTrust.TRUSTED_USER_SCOPED) – 
- [**USER_SCOPED**](#lboxdlib.selectors.filter_sort.TagTrust.USER_SCOPED) – 

###### `lboxdlib.selectors.filter_sort.TagTrust.GLOBAL`

```python
GLOBAL = 'global'
```

###### `lboxdlib.selectors.filter_sort.TagTrust.TRUSTED_USER_SCOPED`

```python
TRUSTED_USER_SCOPED = 'trusted_user_scoped'
```

###### `lboxdlib.selectors.filter_sort.TagTrust.USER_SCOPED`

```python
USER_SCOPED = 'user_scoped'
```

##### `lboxdlib.selectors.filter_sort.build_url`

```python
build_url(parsed, segments, query)
```

Build a Letterboxd URL.

<details class="special-cases" open markdown="1">
<summary>Special cases</summary>

filters=show-shorts+hide-watched
adult

</details>

We preserve literal plus signs for Letterboxd's filters query rather
than allowing urlencode() to turn them into %2B, and we preserve bare
query flags instead of rewriting them as flag=.

##### `lboxdlib.selectors.filter_sort.film_filter_cookie_value`

```python
film_filter_cookie_value(filters)
```

Cookie form:

  filmFilter=show-shorts%20hide-watched

##### `lboxdlib.selectors.filter_sort.film_filter_query_value`

```python
film_filter_query_value(filters)
```

Query form:

  ?filters=show-shorts+hide-watched

##### `lboxdlib.selectors.filter_sort.parse_letterboxd_url`

```python
parse_letterboxd_url(url)
```

##### `lboxdlib.selectors.filter_sort.transform_letterboxd_url`

```python
transform_letterboxd_url(url, transform)
```

#### `lboxdlib.selectors.find_recent_highly_rated_by_friends`

```python
find_recent_highly_rated_by_friends(session, *, min_rating=4.0, start_page=1, stop_page=3, verbose=False)
```

Convenience wrapper for the main use case: recent high-rated activity.

#### `lboxdlib.selectors.parse_letterboxd_url`

```python
parse_letterboxd_url(url)
```

#### `lboxdlib.selectors.rated_viewings`

Select Letterboxd rated viewing rows by star rating.

This module is intentionally read-only. It does not like, follow, unfollow,
or modify Letterboxd state.

It normalizes two existing project extraction paths:

- Activity pages:
    lboxdlib.fetchers.activity.fetch_activities()
    lboxdlib.parsers.activity.ReviewActivity
    lboxdlib.parsers.activity.DiaryActivity
    default activity_filter_preset="diary_reviews" so the fetch request only
    asks for diaryEntries=true and reviews=true

- Normal review pages:
    lboxdlib.fetchers.fetch_reviews()
    lboxdlib.models.typedefs.ReviewSummary via lboxdlib.parsers.reviews.extract_reviews()

The result is a list of RatedViewingSelection objects with consistent fields.

Primary public function: select_rated_viewings().
Legacy alias: select_rated_reviews().

**Classes:**

- [**RatedReviewSelection**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection) – Normalized selected review/diary viewing row.
- [**RatingFilter**](#lboxdlib.selectors.rated_viewings.RatingFilter) – Inclusive rating filter for Letterboxd star ratings.
- [**RatingSelectionResult**](#lboxdlib.selectors.rated_viewings.RatingSelectionResult) – 

**Functions:**

- [**detect_source_kind**](#lboxdlib.selectors.rated_viewings.detect_source_kind) – 
- [**find_recent_highly_rated_by_friends**](#lboxdlib.selectors.rated_viewings.find_recent_highly_rated_by_friends) – Convenience wrapper for the main use case: recent high-rated activity.
- [**select_exact_star_reviews**](#lboxdlib.selectors.rated_viewings.select_exact_star_reviews) – Convenience wrapper for one exact star rating.
- [**select_rated_reviews**](#lboxdlib.selectors.rated_viewings.select_rated_reviews) – Fetch review-like rows from an activity or review URL and filter by rating.
- [**select_rated_viewings**](#lboxdlib.selectors.rated_viewings.select_rated_viewings) – Fetch review and diary/rated-viewing rows and return those in a rating range.
- [**select_rating_range**](#lboxdlib.selectors.rated_viewings.select_rating_range) – Convenience name for inclusive rating-range discovery.
- [**select_star_range_reviews**](#lboxdlib.selectors.rated_viewings.select_star_range_reviews) – Convenience wrapper for an inclusive rating range.

**Attributes:**

- [**RatedViewingSelection**](#lboxdlib.selectors.rated_viewings.RatedViewingSelection) – 
- [**fetch_rated_reviews**](#lboxdlib.selectors.rated_viewings.fetch_rated_reviews) – 
- [**fetch_rated_viewings**](#lboxdlib.selectors.rated_viewings.fetch_rated_viewings) – 
- [**filter_rated_reviews**](#lboxdlib.selectors.rated_viewings.filter_rated_reviews) – 
- [**filter_rated_viewings**](#lboxdlib.selectors.rated_viewings.filter_rated_viewings) – 

##### `lboxdlib.selectors.rated_viewings.RatedReviewSelection`

```python
RatedReviewSelection(source, source_url, owner=None, owner_display_name=None, film_slug=None, film_name=None, film_year=None, film_lid=None, film_uid=None, rating=None, rating_text=None, review_url=None, diary_url=None, reviews_url=None, viewing_uid=None, viewing_id=None, review_lid=None, date=None, activity_id=None, viewing_action=None, review_text=None, full_text_url=None, liked_film=None, likes_count=None, likes_url=None, comments_count=None, comments_url=None, raw_type=None)
```

Normalized selected review/diary viewing row.

**Functions:**

- [**to_dict**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.to_dict) – 

**Attributes:**

- [**absolute_diary_url**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.absolute_diary_url) (<code>[str](#str) | None</code>) – 
- [**absolute_review_url**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.absolute_review_url) (<code>[str](#str) | None</code>) – 
- [**activity_id**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.activity_id) (<code>[str](#str) | None</code>) – 
- [**best_url**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.best_url) (<code>[str](#str) | None</code>) – 
- [**comments_count**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.comments_count) (<code>[int](#int) | None</code>) – 
- [**comments_url**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.comments_url) (<code>[str](#str) | None</code>) – 
- [**date**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.date) (<code>[str](#str) | None</code>) – 
- [**diary_url**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.diary_url) (<code>[str](#str) | None</code>) – 
- [**film_lid**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.film_lid) (<code>[str](#str) | None</code>) – 
- [**film_name**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.film_name) (<code>[str](#str) | None</code>) – 
- [**film_slug**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.film_slug) (<code>[str](#str) | None</code>) – 
- [**film_uid**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.film_uid) (<code>[str](#str) | None</code>) – 
- [**film_year**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.film_year) (<code>[int](#int) | None</code>) – 
- [**full_text_url**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.full_text_url) (<code>[str](#str) | None</code>) – 
- [**has_written_review**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.has_written_review) (<code>[bool](#bool)</code>) – 
- [**is_diary_like_entry**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.is_diary_like_entry) (<code>[bool](#bool)</code>) – Best-effort flag: a rated viewing with no parsed written review text.
- [**liked_film**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.liked_film) (<code>[bool](#bool) | None</code>) – 
- [**likes_count**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.likes_count) (<code>[int](#int) | None</code>) – 
- [**likes_url**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.likes_url) (<code>[str](#str) | None</code>) – 
- [**owner**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.owner) (<code>[str](#str) | None</code>) – 
- [**owner_display_name**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.owner_display_name) (<code>[str](#str) | None</code>) – 
- [**rating**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.rating) (<code>[float](#float) | None</code>) – 
- [**rating_text**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.rating_text) (<code>[str](#str) | None</code>) – 
- [**raw_type**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.raw_type) (<code>[str](#str) | None</code>) – 
- [**review_lid**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.review_lid) (<code>[str](#str) | None</code>) – 
- [**review_text**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.review_text) (<code>[str](#str) | None</code>) – 
- [**review_url**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.review_url) (<code>[str](#str) | None</code>) – 
- [**reviews_url**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.reviews_url) (<code>[str](#str) | None</code>) – 
- [**source**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.source) (<code>[SourceKind](#lboxdlib.selectors.rated_viewings.SourceKind)</code>) – 
- [**source_url**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.source_url) (<code>[str](#str)</code>) – 
- [**viewing_action**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.viewing_action) (<code>[str](#str) | None</code>) – 
- [**viewing_id**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.viewing_id) (<code>[int](#int) | None</code>) – 
- [**viewing_uid**](#lboxdlib.selectors.rated_viewings.RatedReviewSelection.viewing_uid) (<code>[str](#str) | None</code>) – 

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.absolute_diary_url`

```python
absolute_diary_url: str | None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.absolute_review_url`

```python
absolute_review_url: str | None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.activity_id`

```python
activity_id: str | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.best_url`

```python
best_url: str | None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.comments_count`

```python
comments_count: int | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.comments_url`

```python
comments_url: str | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.date`

```python
date: str | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.diary_url`

```python
diary_url: str | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.film_lid`

```python
film_lid: str | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.film_name`

```python
film_name: str | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.film_slug`

```python
film_slug: str | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.film_uid`

```python
film_uid: str | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.film_year`

```python
film_year: int | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.full_text_url`

```python
full_text_url: str | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.has_written_review`

```python
has_written_review: bool
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.is_diary_like_entry`

```python
is_diary_like_entry: bool
```

Best-effort flag: a rated viewing with no parsed written review text.

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.liked_film`

```python
liked_film: bool | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.likes_count`

```python
likes_count: int | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.likes_url`

```python
likes_url: str | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.owner`

```python
owner: str | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.owner_display_name`

```python
owner_display_name: str | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.rating`

```python
rating: float | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.rating_text`

```python
rating_text: str | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.raw_type`

```python
raw_type: str | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.review_lid`

```python
review_lid: str | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.review_text`

```python
review_text: str | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.review_url`

```python
review_url: str | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.reviews_url`

```python
reviews_url: str | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.source`

```python
source: SourceKind
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.source_url`

```python
source_url: str
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.to_dict`

```python
to_dict()
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.viewing_action`

```python
viewing_action: str | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.viewing_id`

```python
viewing_id: int | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatedReviewSelection.viewing_uid`

```python
viewing_uid: str | None = None
```

##### `lboxdlib.selectors.rated_viewings.RatedViewingSelection`

```python
RatedViewingSelection = RatedReviewSelection
```

##### `lboxdlib.selectors.rated_viewings.RatingFilter`

```python
RatingFilter(rating=None, ratings=None, min_rating=None, max_rating=None, include_unrated=False)
```

Inclusive rating filter for Letterboxd star ratings.

**Functions:**

- [**matches**](#lboxdlib.selectors.rated_viewings.RatingFilter.matches) – 

**Attributes:**

- [**include_unrated**](#lboxdlib.selectors.rated_viewings.RatingFilter.include_unrated) (<code>[bool](#bool)</code>) – 
- [**max_rating**](#lboxdlib.selectors.rated_viewings.RatingFilter.max_rating) (<code>[float](#float) | None</code>) – 
- [**min_rating**](#lboxdlib.selectors.rated_viewings.RatingFilter.min_rating) (<code>[float](#float) | None</code>) – 
- [**rating**](#lboxdlib.selectors.rated_viewings.RatingFilter.rating) (<code>[float](#float) | None</code>) – 
- [**ratings**](#lboxdlib.selectors.rated_viewings.RatingFilter.ratings) (<code>[set](#set)[[float](#float)] | None</code>) – 

###### `lboxdlib.selectors.rated_viewings.RatingFilter.include_unrated`

```python
include_unrated: bool = False
```

###### `lboxdlib.selectors.rated_viewings.RatingFilter.matches`

```python
matches(value)
```

###### `lboxdlib.selectors.rated_viewings.RatingFilter.max_rating`

```python
max_rating: float | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatingFilter.min_rating`

```python
min_rating: float | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatingFilter.rating`

```python
rating: float | None = None
```

###### `lboxdlib.selectors.rated_viewings.RatingFilter.ratings`

```python
ratings: set[float] | None = None
```

##### `lboxdlib.selectors.rated_viewings.RatingSelectionResult`

```python
RatingSelectionResult(url, source, start_page, stop_page, filter, total_seen=0, total_matched=0, items=list())
```

**Functions:**

- [**sorted_by_rating**](#lboxdlib.selectors.rated_viewings.RatingSelectionResult.sorted_by_rating) – 
- [**to_dict**](#lboxdlib.selectors.rated_viewings.RatingSelectionResult.to_dict) – 
- [**to_json**](#lboxdlib.selectors.rated_viewings.RatingSelectionResult.to_json) – 
- [**write_csv**](#lboxdlib.selectors.rated_viewings.RatingSelectionResult.write_csv) – 

**Attributes:**

- [**filter**](#lboxdlib.selectors.rated_viewings.RatingSelectionResult.filter) (<code>[RatingFilter](#lboxdlib.selectors.rated_viewings.RatingFilter)</code>) – 
- [**items**](#lboxdlib.selectors.rated_viewings.RatingSelectionResult.items) (<code>[list](#list)[[RatedReviewSelection](#lboxdlib.selectors.rated_viewings.RatedReviewSelection)]</code>) – 
- [**source**](#lboxdlib.selectors.rated_viewings.RatingSelectionResult.source) (<code>[SourceKind](#lboxdlib.selectors.rated_viewings.SourceKind)</code>) – 
- [**start_page**](#lboxdlib.selectors.rated_viewings.RatingSelectionResult.start_page) (<code>[int](#int)</code>) – 
- [**stop_page**](#lboxdlib.selectors.rated_viewings.RatingSelectionResult.stop_page) (<code>[int](#int) | None</code>) – 
- [**total_matched**](#lboxdlib.selectors.rated_viewings.RatingSelectionResult.total_matched) (<code>[int](#int)</code>) – 
- [**total_seen**](#lboxdlib.selectors.rated_viewings.RatingSelectionResult.total_seen) (<code>[int](#int)</code>) – 
- [**url**](#lboxdlib.selectors.rated_viewings.RatingSelectionResult.url) (<code>[str](#str)</code>) – 

###### `lboxdlib.selectors.rated_viewings.RatingSelectionResult.filter`

```python
filter: RatingFilter
```

###### `lboxdlib.selectors.rated_viewings.RatingSelectionResult.items`

```python
items: list[RatedReviewSelection] = field(default_factory=list)
```

###### `lboxdlib.selectors.rated_viewings.RatingSelectionResult.sorted_by_rating`

```python
sorted_by_rating(*, reverse=True)
```

###### `lboxdlib.selectors.rated_viewings.RatingSelectionResult.source`

```python
source: SourceKind
```

###### `lboxdlib.selectors.rated_viewings.RatingSelectionResult.start_page`

```python
start_page: int
```

###### `lboxdlib.selectors.rated_viewings.RatingSelectionResult.stop_page`

```python
stop_page: int | None
```

###### `lboxdlib.selectors.rated_viewings.RatingSelectionResult.to_dict`

```python
to_dict()
```

###### `lboxdlib.selectors.rated_viewings.RatingSelectionResult.to_json`

```python
to_json(*, indent=2)
```

###### `lboxdlib.selectors.rated_viewings.RatingSelectionResult.total_matched`

```python
total_matched: int = 0
```

###### `lboxdlib.selectors.rated_viewings.RatingSelectionResult.total_seen`

```python
total_seen: int = 0
```

###### `lboxdlib.selectors.rated_viewings.RatingSelectionResult.url`

```python
url: str
```

###### `lboxdlib.selectors.rated_viewings.RatingSelectionResult.write_csv`

```python
write_csv(path)
```

##### `lboxdlib.selectors.rated_viewings.detect_source_kind`

```python
detect_source_kind(url)
```

##### `lboxdlib.selectors.rated_viewings.fetch_rated_reviews`

```python
fetch_rated_reviews = select_rated_reviews
```

##### `lboxdlib.selectors.rated_viewings.fetch_rated_viewings`

```python
fetch_rated_viewings = select_rated_viewings
```

##### `lboxdlib.selectors.rated_viewings.filter_rated_reviews`

```python
filter_rated_reviews = select_rated_reviews
```

##### `lboxdlib.selectors.rated_viewings.filter_rated_viewings`

```python
filter_rated_viewings = select_rated_viewings
```

##### `lboxdlib.selectors.rated_viewings.find_recent_highly_rated_by_friends`

```python
find_recent_highly_rated_by_friends(session, *, min_rating=4.0, start_page=1, stop_page=3, verbose=False)
```

Convenience wrapper for the main use case: recent high-rated activity.

##### `lboxdlib.selectors.rated_viewings.select_exact_star_reviews`

```python
select_exact_star_reviews(session, *, url=DEFAULT_ACTIVITY_URL, rating, start_page=1, stop_page=None, activity_filter_preset='diary_reviews', activity_filters=None, verbose=False)
```

Convenience wrapper for one exact star rating.

##### `lboxdlib.selectors.rated_viewings.select_rated_reviews`

```python
select_rated_reviews(session, *, url=DEFAULT_ACTIVITY_URL, start_page=1, stop_page=None, rating=None, ratings=None, min_rating=None, max_rating=None, include_unrated=False, activity_filter_preset='diary_reviews', activity_filters=None, verbose=False)
```

Fetch review-like rows from an activity or review URL and filter by rating.

**Parameters:**

- **session** (<code>[Any](#typing.Any)</code>) – 
Signed-in curl_cffi/requests-like Letterboxd session.
- **url** (<code>[str](#str)</code>) – 
Activity URL or normal review URL. Defaults to /activity/.
- **start_page** (<code>[int](#int)</code>) – 
1-based page to start fetching.
- **stop_page** (<code>[int](#int) | None</code>) – 
Inclusive final page. None means continue until the underlying
fetcher exhausts pages.
- **rating** (<code>[float](#float) | [str](#str) | None</code>) – 
Exact rating to match, e.g. 5, 4.5, "★★★★½".
- **ratings** (<code>[Iterable](#typing.Iterable)[[float](#float) | [str](#str)] | None</code>) – 
Set/list of exact ratings to match, e.g. [4, 4.5, 5].
- **min_rating** (<code>[float](#float) | [str](#str) | None</code>) – 
Inclusive lower bound, e.g. 4.
- **max_rating** (<code>[float](#float) | [str](#str) | None</code>) – 
Inclusive upper bound, e.g. 5.
- **include_unrated** (<code>[bool](#bool)</code>) – 
If True, include unrated rows when they otherwise pass filters.
Usually leave False for star-rating discovery.
- **activity_filter_preset** (<code>[str](#str)</code>) – 
Activity-only. Defaults to "diary_reviews", which requests only
diaryEntries=true and reviews=true from the activity AJAX feed.
This avoids compact reference rows such as reviewLikes and
reviewComments at the fetch layer.
- **activity_filters** (<code>[Any](#typing.Any) | None</code>) – 
Activity-only explicit filter override, passed through to
lboxdlib.fetchers.activity.fetch_activities().

With no rating/range arguments, this returns all rated rows.

##### `lboxdlib.selectors.rated_viewings.select_rated_viewings`

```python
select_rated_viewings(session, *, url=DEFAULT_ACTIVITY_URL, start_page=1, stop_page=None, min_rating=None, max_rating=None, rating=None, ratings=None, include_unrated=False, include_reviews=True, include_diary_entries=True, activity_filter_preset='diary_reviews', activity_filters=None, verbose=False)
```

Fetch review and diary/rated-viewing rows and return those in a rating range.

This is the primary function for the discovery use case. It handles both:

- activity pages such as ``https://letterboxd.com/activity/``; and
- non-activity review pages such as ``/{user}/reviews/`` or
  ``/{user}/film/{film}/reviews/``.

Activity pages are fetched with the ``diary_reviews`` filter preset by
default, which asks Letterboxd only for ``diaryEntries=true`` and
``reviews=true``. Compact social references such as "Alice liked Bob's
★★★★ review of Film" are not returned by this selector because they parse
as ReviewReferenceActivity, not ReviewActivity or DiaryActivity.

Rating bounds are inclusive. With no rating arguments, all rated rows are
returned.

##### `lboxdlib.selectors.rated_viewings.select_rating_range`

```python
select_rating_range(session, *, url=DEFAULT_ACTIVITY_URL, min_rating, max_rating=5.0, start_page=1, stop_page=None, include_reviews=True, include_diary_entries=True, activity_filter_preset='diary_reviews', activity_filters=None, verbose=False)
```

Convenience name for inclusive rating-range discovery.

##### `lboxdlib.selectors.rated_viewings.select_star_range_reviews`

```python
select_star_range_reviews(session, *, url=DEFAULT_ACTIVITY_URL, min_rating, max_rating=5.0, start_page=1, stop_page=None, activity_filter_preset='diary_reviews', activity_filters=None, verbose=False)
```

Convenience wrapper for an inclusive rating range.

#### `lboxdlib.selectors.select_exact_star_reviews`

```python
select_exact_star_reviews(session, *, url=DEFAULT_ACTIVITY_URL, rating, start_page=1, stop_page=None, activity_filter_preset='diary_reviews', activity_filters=None, verbose=False)
```

Convenience wrapper for one exact star rating.

#### `lboxdlib.selectors.select_rated_reviews`

```python
select_rated_reviews(session, *, url=DEFAULT_ACTIVITY_URL, start_page=1, stop_page=None, rating=None, ratings=None, min_rating=None, max_rating=None, include_unrated=False, activity_filter_preset='diary_reviews', activity_filters=None, verbose=False)
```

Fetch review-like rows from an activity or review URL and filter by rating.

**Parameters:**

- **session** (<code>[Any](#typing.Any)</code>) – 
Signed-in curl_cffi/requests-like Letterboxd session.
- **url** (<code>[str](#str)</code>) – 
Activity URL or normal review URL. Defaults to /activity/.
- **start_page** (<code>[int](#int)</code>) – 
1-based page to start fetching.
- **stop_page** (<code>[int](#int) | None</code>) – 
Inclusive final page. None means continue until the underlying
fetcher exhausts pages.
- **rating** (<code>[float](#float) | [str](#str) | None</code>) – 
Exact rating to match, e.g. 5, 4.5, "★★★★½".
- **ratings** (<code>[Iterable](#typing.Iterable)[[float](#float) | [str](#str)] | None</code>) – 
Set/list of exact ratings to match, e.g. [4, 4.5, 5].
- **min_rating** (<code>[float](#float) | [str](#str) | None</code>) – 
Inclusive lower bound, e.g. 4.
- **max_rating** (<code>[float](#float) | [str](#str) | None</code>) – 
Inclusive upper bound, e.g. 5.
- **include_unrated** (<code>[bool](#bool)</code>) – 
If True, include unrated rows when they otherwise pass filters.
Usually leave False for star-rating discovery.
- **activity_filter_preset** (<code>[str](#str)</code>) – 
Activity-only. Defaults to "diary_reviews", which requests only
diaryEntries=true and reviews=true from the activity AJAX feed.
This avoids compact reference rows such as reviewLikes and
reviewComments at the fetch layer.
- **activity_filters** (<code>[Any](#typing.Any) | None</code>) – 
Activity-only explicit filter override, passed through to
lboxdlib.fetchers.activity.fetch_activities().

With no rating/range arguments, this returns all rated rows.

#### `lboxdlib.selectors.select_rated_viewings`

```python
select_rated_viewings(session, *, url=DEFAULT_ACTIVITY_URL, start_page=1, stop_page=None, min_rating=None, max_rating=None, rating=None, ratings=None, include_unrated=False, include_reviews=True, include_diary_entries=True, activity_filter_preset='diary_reviews', activity_filters=None, verbose=False)
```

Fetch review and diary/rated-viewing rows and return those in a rating range.

This is the primary function for the discovery use case. It handles both:

- activity pages such as ``https://letterboxd.com/activity/``; and
- non-activity review pages such as ``/{user}/reviews/`` or
  ``/{user}/film/{film}/reviews/``.

Activity pages are fetched with the ``diary_reviews`` filter preset by
default, which asks Letterboxd only for ``diaryEntries=true`` and
``reviews=true``. Compact social references such as "Alice liked Bob's
★★★★ review of Film" are not returned by this selector because they parse
as ReviewReferenceActivity, not ReviewActivity or DiaryActivity.

Rating bounds are inclusive. With no rating arguments, all rated rows are
returned.

#### `lboxdlib.selectors.select_rating_range`

```python
select_rating_range(session, *, url=DEFAULT_ACTIVITY_URL, min_rating, max_rating=5.0, start_page=1, stop_page=None, include_reviews=True, include_diary_entries=True, activity_filter_preset='diary_reviews', activity_filters=None, verbose=False)
```

Convenience name for inclusive rating-range discovery.

#### `lboxdlib.selectors.select_star_range_reviews`

```python
select_star_range_reviews(session, *, url=DEFAULT_ACTIVITY_URL, min_rating, max_rating=5.0, start_page=1, stop_page=None, activity_filter_preset='diary_reviews', activity_filters=None, verbose=False)
```

Convenience wrapper for an inclusive rating range.

#### `lboxdlib.selectors.transform_letterboxd_url`

```python
transform_letterboxd_url(url, transform)
```

### `lboxdlib.workflows`

Multi-step workflows built from lboxdlib fetchers, selectors, and actions.

**Modules:**

- [**batch_like_reviews**](#lboxdlib.workflows.batch_like_reviews) – Batch-like Letterboxd reviews from activity pages or review pages using sane
- [**film_recommendations**](#lboxdlib.workflows.film_recommendations) – Collect Letterboxd's recommendations for one film.
- [**incoming_engagement**](#lboxdlib.workflows.incoming_engagement) – Incoming-activity engagement report for Letterboxd.
- [**reciprocal_follow_cleanup**](#lboxdlib.workflows.reciprocal_follow_cleanup) – Unfollow Letterboxd users who do not follow the signed-in viewer back.
- [**scrape_films**](#lboxdlib.workflows.scrape_films) – Command-line tool to scrape FilmSummary records from a Letterboxd page.

**Classes:**

- [**BatchLikeResult**](#lboxdlib.workflows.BatchLikeResult) – 
- [**MultiSourceBatchLikeResult**](#lboxdlib.workflows.MultiSourceBatchLikeResult) – Aggregate outcome with individual results in input URL order.
- [**ReciprocalCleanupResult**](#lboxdlib.workflows.ReciprocalCleanupResult) – 
- [**ReciprocalUserDecision**](#lboxdlib.workflows.ReciprocalUserDecision) – Decision made for one user that the viewer follows.
- [**ReviewLikeCandidate**](#lboxdlib.workflows.ReviewLikeCandidate) – Normalized candidate for setting a review/viewing like state.
- [**ReviewLikeFailure**](#lboxdlib.workflows.ReviewLikeFailure) – 

**Functions:**

- [**batch_like_reviews_from_urls**](#lboxdlib.workflows.batch_like_reviews_from_urls) – Like reviews in pseudo-random batches drawn from multiple source URLs.
- [**compare_two_lists**](#lboxdlib.workflows.compare_two_lists) – Fetch all films from two Letterboxd URLs and compare them.
- [**enrich_films_with_omdb_plots**](#lboxdlib.workflows.enrich_films_with_omdb_plots) – Add full OMDb plots to FilmSummary records in place.
- [**fetch_all_films**](#lboxdlib.workflows.fetch_all_films) – Fetch FilmSummary records from a Letterboxd URL.
- [**fetch_film_recommendations**](#lboxdlib.workflows.fetch_film_recommendations) – Fetch the similar, themes, and nanogenres tabs for a Letterboxd film slug.
- [**incoming_engagement_report**](#lboxdlib.workflows.incoming_engagement_report) – Count incoming activity appearances for users the signed-in user follows.
- [**like_num_reviews**](#lboxdlib.workflows.like_num_reviews) – Create ``count`` new review likes, or stop when the source is exhausted.
- [**like_page_range_reviews**](#lboxdlib.workflows.like_page_range_reviews) – Like eligible reviews from an inclusive page range.
- [**like_until_liked_reviews**](#lboxdlib.workflows.like_until_liked_reviews) – Like reviews until a run of already-liked reviews suggests overlap.
- [**list_diff**](#lboxdlib.workflows.list_diff) – Compare two lists of FilmSummary objects and return the differences.
- [**unfollow_nonfollowers**](#lboxdlib.workflows.unfollow_nonfollowers) – Unfollow users the viewer follows who do not follow the viewer back.

#### `lboxdlib.workflows.BatchLikeResult`

```python
BatchLikeResult(url, source, start_page, stop_page, like_count, interval=0.0, min_rating=None, max_rating=None, pages_scanned=0, candidates_seen=0, skipped_own_reviews=0, skipped_already_liked=0, skipped_unrated=0, skipped_below_min_rating=0, skipped_above_max_rating=0, skipped_missing_target=0, like_attempts=0, liked=0, failures=list(), stop_reason=None)
```

**Functions:**

- [**to_dict**](#lboxdlib.workflows.BatchLikeResult.to_dict) – 
- [**to_json**](#lboxdlib.workflows.BatchLikeResult.to_json) – 

**Attributes:**

- [**candidates_seen**](#lboxdlib.workflows.BatchLikeResult.candidates_seen) (<code>[int](#int)</code>) – 
- [**failures**](#lboxdlib.workflows.BatchLikeResult.failures) (<code>[list](#list)[[ReviewLikeFailure](#lboxdlib.workflows.batch_like_reviews.ReviewLikeFailure)]</code>) – 
- [**interval**](#lboxdlib.workflows.BatchLikeResult.interval) (<code>[Interval](#lboxdlib.workflows.batch_like_reviews.Interval)</code>) – 
- [**like_attempts**](#lboxdlib.workflows.BatchLikeResult.like_attempts) (<code>[int](#int)</code>) – 
- [**like_count**](#lboxdlib.workflows.BatchLikeResult.like_count) (<code>[int](#int) | None</code>) – 
- [**liked**](#lboxdlib.workflows.BatchLikeResult.liked) (<code>[int](#int)</code>) – 
- [**max_rating**](#lboxdlib.workflows.BatchLikeResult.max_rating) (<code>[float](#float) | None</code>) – 
- [**min_rating**](#lboxdlib.workflows.BatchLikeResult.min_rating) (<code>[float](#float) | None</code>) – 
- [**pages_scanned**](#lboxdlib.workflows.BatchLikeResult.pages_scanned) (<code>[int](#int)</code>) – 
- [**skipped_above_max_rating**](#lboxdlib.workflows.BatchLikeResult.skipped_above_max_rating) (<code>[int](#int)</code>) – 
- [**skipped_already_liked**](#lboxdlib.workflows.BatchLikeResult.skipped_already_liked) (<code>[int](#int)</code>) – 
- [**skipped_below_min_rating**](#lboxdlib.workflows.BatchLikeResult.skipped_below_min_rating) (<code>[int](#int)</code>) – 
- [**skipped_missing_target**](#lboxdlib.workflows.BatchLikeResult.skipped_missing_target) (<code>[int](#int)</code>) – 
- [**skipped_own_reviews**](#lboxdlib.workflows.BatchLikeResult.skipped_own_reviews) (<code>[int](#int)</code>) – 
- [**skipped_unrated**](#lboxdlib.workflows.BatchLikeResult.skipped_unrated) (<code>[int](#int)</code>) – 
- [**source**](#lboxdlib.workflows.BatchLikeResult.source) (<code>[SourceKind](#lboxdlib.workflows.batch_like_reviews.SourceKind)</code>) – 
- [**start_page**](#lboxdlib.workflows.BatchLikeResult.start_page) (<code>[int](#int)</code>) – 
- [**stop_page**](#lboxdlib.workflows.BatchLikeResult.stop_page) (<code>[int](#int) | None</code>) – 
- [**stop_reason**](#lboxdlib.workflows.BatchLikeResult.stop_reason) (<code>[StopReason](#lboxdlib.workflows.batch_like_reviews.StopReason) | None</code>) – 
- [**url**](#lboxdlib.workflows.BatchLikeResult.url) (<code>[str](#str)</code>) – 

##### `lboxdlib.workflows.BatchLikeResult.candidates_seen`

```python
candidates_seen: int = 0
```

##### `lboxdlib.workflows.BatchLikeResult.failures`

```python
failures: list[ReviewLikeFailure] = field(default_factory=list)
```

##### `lboxdlib.workflows.BatchLikeResult.interval`

```python
interval: Interval = 0.0
```

##### `lboxdlib.workflows.BatchLikeResult.like_attempts`

```python
like_attempts: int = 0
```

##### `lboxdlib.workflows.BatchLikeResult.like_count`

```python
like_count: int | None
```

##### `lboxdlib.workflows.BatchLikeResult.liked`

```python
liked: int = 0
```

##### `lboxdlib.workflows.BatchLikeResult.max_rating`

```python
max_rating: float | None = None
```

##### `lboxdlib.workflows.BatchLikeResult.min_rating`

```python
min_rating: float | None = None
```

##### `lboxdlib.workflows.BatchLikeResult.pages_scanned`

```python
pages_scanned: int = 0
```

##### `lboxdlib.workflows.BatchLikeResult.skipped_above_max_rating`

```python
skipped_above_max_rating: int = 0
```

##### `lboxdlib.workflows.BatchLikeResult.skipped_already_liked`

```python
skipped_already_liked: int = 0
```

##### `lboxdlib.workflows.BatchLikeResult.skipped_below_min_rating`

```python
skipped_below_min_rating: int = 0
```

##### `lboxdlib.workflows.BatchLikeResult.skipped_missing_target`

```python
skipped_missing_target: int = 0
```

##### `lboxdlib.workflows.BatchLikeResult.skipped_own_reviews`

```python
skipped_own_reviews: int = 0
```

##### `lboxdlib.workflows.BatchLikeResult.skipped_unrated`

```python
skipped_unrated: int = 0
```

##### `lboxdlib.workflows.BatchLikeResult.source`

```python
source: SourceKind
```

##### `lboxdlib.workflows.BatchLikeResult.start_page`

```python
start_page: int
```

##### `lboxdlib.workflows.BatchLikeResult.stop_page`

```python
stop_page: int | None
```

##### `lboxdlib.workflows.BatchLikeResult.stop_reason`

```python
stop_reason: StopReason | None = None
```

##### `lboxdlib.workflows.BatchLikeResult.to_dict`

```python
to_dict()
```

##### `lboxdlib.workflows.BatchLikeResult.to_json`

```python
to_json(*, indent=2)
```

##### `lboxdlib.workflows.BatchLikeResult.url`

```python
url: str
```

#### `lboxdlib.workflows.MultiSourceBatchLikeResult`

```python
MultiSourceBatchLikeResult(source_results, like_count, min_batch_size, max_batch_size, seed, stop_reason=None)
```

Aggregate outcome with individual results in input URL order.

A source's ``stop_reason`` remains ``None`` when the overall run stops
before that source is exhausted. Its ``like_count`` is uncapped; the cap
on this result applies across all sources.

**Functions:**

- [**to_dict**](#lboxdlib.workflows.MultiSourceBatchLikeResult.to_dict) – 
- [**to_json**](#lboxdlib.workflows.MultiSourceBatchLikeResult.to_json) – 

**Attributes:**

- [**failures**](#lboxdlib.workflows.MultiSourceBatchLikeResult.failures) (<code>[list](#list)[[ReviewLikeFailure](#lboxdlib.workflows.batch_like_reviews.ReviewLikeFailure)]</code>) – 
- [**like_attempts**](#lboxdlib.workflows.MultiSourceBatchLikeResult.like_attempts) (<code>[int](#int)</code>) – 
- [**like_count**](#lboxdlib.workflows.MultiSourceBatchLikeResult.like_count) (<code>[int](#int) | None</code>) – 
- [**liked**](#lboxdlib.workflows.MultiSourceBatchLikeResult.liked) (<code>[int](#int)</code>) – 
- [**max_batch_size**](#lboxdlib.workflows.MultiSourceBatchLikeResult.max_batch_size) (<code>[int](#int)</code>) – 
- [**min_batch_size**](#lboxdlib.workflows.MultiSourceBatchLikeResult.min_batch_size) (<code>[int](#int)</code>) – 
- [**pages_scanned**](#lboxdlib.workflows.MultiSourceBatchLikeResult.pages_scanned) (<code>[int](#int)</code>) – 
- [**seed**](#lboxdlib.workflows.MultiSourceBatchLikeResult.seed) (<code>[int](#int) | None</code>) – 
- [**source_results**](#lboxdlib.workflows.MultiSourceBatchLikeResult.source_results) (<code>[list](#list)[[BatchLikeResult](#lboxdlib.workflows.batch_like_reviews.BatchLikeResult)]</code>) – 
- [**stop_reason**](#lboxdlib.workflows.MultiSourceBatchLikeResult.stop_reason) (<code>[Literal](#typing.Literal)['like_count_reached', 'rate_limited', 'authentication_failed', 'sources_exhausted'] | None</code>) – 

##### `lboxdlib.workflows.MultiSourceBatchLikeResult.failures`

```python
failures: list[ReviewLikeFailure]
```

##### `lboxdlib.workflows.MultiSourceBatchLikeResult.like_attempts`

```python
like_attempts: int
```

##### `lboxdlib.workflows.MultiSourceBatchLikeResult.like_count`

```python
like_count: int | None
```

##### `lboxdlib.workflows.MultiSourceBatchLikeResult.liked`

```python
liked: int
```

##### `lboxdlib.workflows.MultiSourceBatchLikeResult.max_batch_size`

```python
max_batch_size: int
```

##### `lboxdlib.workflows.MultiSourceBatchLikeResult.min_batch_size`

```python
min_batch_size: int
```

##### `lboxdlib.workflows.MultiSourceBatchLikeResult.pages_scanned`

```python
pages_scanned: int
```

##### `lboxdlib.workflows.MultiSourceBatchLikeResult.seed`

```python
seed: int | None
```

##### `lboxdlib.workflows.MultiSourceBatchLikeResult.source_results`

```python
source_results: list[BatchLikeResult]
```

##### `lboxdlib.workflows.MultiSourceBatchLikeResult.stop_reason`

```python
stop_reason: Literal['like_count_reached', 'rate_limited', 'authentication_failed', 'sources_exhausted'] | None = None
```

##### `lboxdlib.workflows.MultiSourceBatchLikeResult.to_dict`

```python
to_dict()
```

##### `lboxdlib.workflows.MultiSourceBatchLikeResult.to_json`

```python
to_json(*, indent=2)
```

#### `lboxdlib.workflows.ReciprocalCleanupResult`

```python
ReciprocalCleanupResult(viewer_slug, following_url, followers_url, following_count, followers_count, keep_count, checked_count, reciprocal_count, keep_list_count, candidate_unfollow_count, unfollowed_count, failed_count, dry_run, follower_source='live', decisions=list())
```

**Functions:**

- [**as_dict**](#lboxdlib.workflows.ReciprocalCleanupResult.as_dict) – 
- [**summary**](#lboxdlib.workflows.ReciprocalCleanupResult.summary) – 

**Attributes:**

- [**candidate_unfollow_count**](#lboxdlib.workflows.ReciprocalCleanupResult.candidate_unfollow_count) (<code>[int](#int)</code>) – 
- [**checked_count**](#lboxdlib.workflows.ReciprocalCleanupResult.checked_count) (<code>[int](#int)</code>) – 
- [**decisions**](#lboxdlib.workflows.ReciprocalCleanupResult.decisions) (<code>[list](#list)[[ReciprocalUserDecision](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalUserDecision)]</code>) – 
- [**dry_run**](#lboxdlib.workflows.ReciprocalCleanupResult.dry_run) (<code>[bool](#bool)</code>) – 
- [**failed_count**](#lboxdlib.workflows.ReciprocalCleanupResult.failed_count) (<code>[int](#int)</code>) – 
- [**follower_source**](#lboxdlib.workflows.ReciprocalCleanupResult.follower_source) (<code>[str](#str)</code>) – 
- [**followers_count**](#lboxdlib.workflows.ReciprocalCleanupResult.followers_count) (<code>[int](#int)</code>) – 
- [**followers_url**](#lboxdlib.workflows.ReciprocalCleanupResult.followers_url) (<code>[str](#str)</code>) – 
- [**following_count**](#lboxdlib.workflows.ReciprocalCleanupResult.following_count) (<code>[int](#int)</code>) – 
- [**following_url**](#lboxdlib.workflows.ReciprocalCleanupResult.following_url) (<code>[str](#str)</code>) – 
- [**keep_count**](#lboxdlib.workflows.ReciprocalCleanupResult.keep_count) (<code>[int](#int)</code>) – 
- [**keep_list_count**](#lboxdlib.workflows.ReciprocalCleanupResult.keep_list_count) (<code>[int](#int)</code>) – 
- [**reciprocal_count**](#lboxdlib.workflows.ReciprocalCleanupResult.reciprocal_count) (<code>[int](#int)</code>) – 
- [**unfollowed_count**](#lboxdlib.workflows.ReciprocalCleanupResult.unfollowed_count) (<code>[int](#int)</code>) – 
- [**viewer_slug**](#lboxdlib.workflows.ReciprocalCleanupResult.viewer_slug) (<code>[str](#str)</code>) – 

##### `lboxdlib.workflows.ReciprocalCleanupResult.as_dict`

```python
as_dict(*, include_decisions=True)
```

##### `lboxdlib.workflows.ReciprocalCleanupResult.candidate_unfollow_count`

```python
candidate_unfollow_count: int
```

##### `lboxdlib.workflows.ReciprocalCleanupResult.checked_count`

```python
checked_count: int
```

##### `lboxdlib.workflows.ReciprocalCleanupResult.decisions`

```python
decisions: list[ReciprocalUserDecision] = field(default_factory=list)
```

##### `lboxdlib.workflows.ReciprocalCleanupResult.dry_run`

```python
dry_run: bool
```

##### `lboxdlib.workflows.ReciprocalCleanupResult.failed_count`

```python
failed_count: int
```

##### `lboxdlib.workflows.ReciprocalCleanupResult.follower_source`

```python
follower_source: str = 'live'
```

##### `lboxdlib.workflows.ReciprocalCleanupResult.followers_count`

```python
followers_count: int
```

##### `lboxdlib.workflows.ReciprocalCleanupResult.followers_url`

```python
followers_url: str
```

##### `lboxdlib.workflows.ReciprocalCleanupResult.following_count`

```python
following_count: int
```

##### `lboxdlib.workflows.ReciprocalCleanupResult.following_url`

```python
following_url: str
```

##### `lboxdlib.workflows.ReciprocalCleanupResult.keep_count`

```python
keep_count: int
```

##### `lboxdlib.workflows.ReciprocalCleanupResult.keep_list_count`

```python
keep_list_count: int
```

##### `lboxdlib.workflows.ReciprocalCleanupResult.reciprocal_count`

```python
reciprocal_count: int
```

##### `lboxdlib.workflows.ReciprocalCleanupResult.summary`

```python
summary()
```

##### `lboxdlib.workflows.ReciprocalCleanupResult.unfollowed_count`

```python
unfollowed_count: int
```

##### `lboxdlib.workflows.ReciprocalCleanupResult.viewer_slug`

```python
viewer_slug: str
```

#### `lboxdlib.workflows.ReciprocalUserDecision`

```python
ReciprocalUserDecision(slug, display_name=None, url=None, follows_viewer=False, kept=False, should_unfollow=False, action='keep', reason=None, follow_result=None, error=None)
```

Decision made for one user that the viewer follows.

**Attributes:**

- [**action**](#lboxdlib.workflows.ReciprocalUserDecision.action) (<code>[str](#str)</code>) – 
- [**display_name**](#lboxdlib.workflows.ReciprocalUserDecision.display_name) (<code>[str](#str) | None</code>) – 
- [**error**](#lboxdlib.workflows.ReciprocalUserDecision.error) (<code>[str](#str) | None</code>) – 
- [**follow_result**](#lboxdlib.workflows.ReciprocalUserDecision.follow_result) (<code>[FollowResult](#lboxdlib.actions.follows.FollowResult) | None</code>) – 
- [**follows_viewer**](#lboxdlib.workflows.ReciprocalUserDecision.follows_viewer) (<code>[bool](#bool)</code>) – 
- [**kept**](#lboxdlib.workflows.ReciprocalUserDecision.kept) (<code>[bool](#bool)</code>) – 
- [**reason**](#lboxdlib.workflows.ReciprocalUserDecision.reason) (<code>[str](#str) | None</code>) – 
- [**should_unfollow**](#lboxdlib.workflows.ReciprocalUserDecision.should_unfollow) (<code>[bool](#bool)</code>) – 
- [**slug**](#lboxdlib.workflows.ReciprocalUserDecision.slug) (<code>[str](#str)</code>) – 
- [**url**](#lboxdlib.workflows.ReciprocalUserDecision.url) (<code>[str](#str) | None</code>) – 

##### `lboxdlib.workflows.ReciprocalUserDecision.action`

```python
action: str = 'keep'
```

##### `lboxdlib.workflows.ReciprocalUserDecision.display_name`

```python
display_name: str | None = None
```

##### `lboxdlib.workflows.ReciprocalUserDecision.error`

```python
error: str | None = None
```

##### `lboxdlib.workflows.ReciprocalUserDecision.follow_result`

```python
follow_result: FollowResult | None = None
```

##### `lboxdlib.workflows.ReciprocalUserDecision.follows_viewer`

```python
follows_viewer: bool = False
```

##### `lboxdlib.workflows.ReciprocalUserDecision.kept`

```python
kept: bool = False
```

##### `lboxdlib.workflows.ReciprocalUserDecision.reason`

```python
reason: str | None = None
```

##### `lboxdlib.workflows.ReciprocalUserDecision.should_unfollow`

```python
should_unfollow: bool = False
```

##### `lboxdlib.workflows.ReciprocalUserDecision.slug`

```python
slug: str
```

##### `lboxdlib.workflows.ReciprocalUserDecision.url`

```python
url: str | None = None
```

#### `lboxdlib.workflows.ReviewLikeCandidate`

```python
ReviewLikeCandidate(source, source_url, page_number, owner=None, film_slug=None, review_url=None, viewing_uid=None, viewing_id=None, rating=None, already_liked=None, raw_type=None)
```

Normalized candidate for setting a review/viewing like state.

**Attributes:**

- [**already_liked**](#lboxdlib.workflows.ReviewLikeCandidate.already_liked) (<code>[bool](#bool) | None</code>) – 
- [**film_slug**](#lboxdlib.workflows.ReviewLikeCandidate.film_slug) (<code>[str](#str) | None</code>) – 
- [**owner**](#lboxdlib.workflows.ReviewLikeCandidate.owner) (<code>[str](#str) | None</code>) – 
- [**page_number**](#lboxdlib.workflows.ReviewLikeCandidate.page_number) (<code>[int](#int)</code>) – 
- [**rating**](#lboxdlib.workflows.ReviewLikeCandidate.rating) (<code>[float](#float) | None</code>) – 
- [**raw_type**](#lboxdlib.workflows.ReviewLikeCandidate.raw_type) (<code>[str](#str) | None</code>) – 
- [**review_url**](#lboxdlib.workflows.ReviewLikeCandidate.review_url) (<code>[str](#str) | None</code>) – 
- [**source**](#lboxdlib.workflows.ReviewLikeCandidate.source) (<code>[SourceKind](#lboxdlib.workflows.batch_like_reviews.SourceKind)</code>) – 
- [**source_url**](#lboxdlib.workflows.ReviewLikeCandidate.source_url) (<code>[str](#str)</code>) – 
- [**target**](#lboxdlib.workflows.ReviewLikeCandidate.target) (<code>[int](#int) | [str](#str)</code>) – Return the best target accepted by lboxdlib.actions.likes.like_review.
- [**viewing_id**](#lboxdlib.workflows.ReviewLikeCandidate.viewing_id) (<code>[int](#int) | None</code>) – 
- [**viewing_uid**](#lboxdlib.workflows.ReviewLikeCandidate.viewing_uid) (<code>[str](#str) | None</code>) – 

##### `lboxdlib.workflows.ReviewLikeCandidate.already_liked`

```python
already_liked: bool | None = None
```

##### `lboxdlib.workflows.ReviewLikeCandidate.film_slug`

```python
film_slug: str | None = None
```

##### `lboxdlib.workflows.ReviewLikeCandidate.owner`

```python
owner: str | None = None
```

##### `lboxdlib.workflows.ReviewLikeCandidate.page_number`

```python
page_number: int
```

##### `lboxdlib.workflows.ReviewLikeCandidate.rating`

```python
rating: float | None = None
```

##### `lboxdlib.workflows.ReviewLikeCandidate.raw_type`

```python
raw_type: str | None = None
```

##### `lboxdlib.workflows.ReviewLikeCandidate.review_url`

```python
review_url: str | None = None
```

##### `lboxdlib.workflows.ReviewLikeCandidate.source`

```python
source: SourceKind
```

##### `lboxdlib.workflows.ReviewLikeCandidate.source_url`

```python
source_url: str
```

##### `lboxdlib.workflows.ReviewLikeCandidate.target`

```python
target: int | str
```

Return the best target accepted by lboxdlib.actions.likes.like_review.

##### `lboxdlib.workflows.ReviewLikeCandidate.viewing_id`

```python
viewing_id: int | None = None
```

##### `lboxdlib.workflows.ReviewLikeCandidate.viewing_uid`

```python
viewing_uid: str | None = None
```

#### `lboxdlib.workflows.ReviewLikeFailure`

```python
ReviewLikeFailure(candidate, error_type, error, page_number=None, url=None)
```

**Attributes:**

- [**candidate**](#lboxdlib.workflows.ReviewLikeFailure.candidate) (<code>[ReviewLikeCandidate](#lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate) | None</code>) – 
- [**error**](#lboxdlib.workflows.ReviewLikeFailure.error) (<code>[str](#str)</code>) – 
- [**error_type**](#lboxdlib.workflows.ReviewLikeFailure.error_type) (<code>[str](#str)</code>) – 
- [**page_number**](#lboxdlib.workflows.ReviewLikeFailure.page_number) (<code>[int](#int) | None</code>) – 
- [**url**](#lboxdlib.workflows.ReviewLikeFailure.url) (<code>[str](#str) | None</code>) – 

##### `lboxdlib.workflows.ReviewLikeFailure.candidate`

```python
candidate: ReviewLikeCandidate | None
```

##### `lboxdlib.workflows.ReviewLikeFailure.error`

```python
error: str
```

##### `lboxdlib.workflows.ReviewLikeFailure.error_type`

```python
error_type: str
```

##### `lboxdlib.workflows.ReviewLikeFailure.page_number`

```python
page_number: int | None = None
```

##### `lboxdlib.workflows.ReviewLikeFailure.url`

```python
url: str | None = None
```

#### `lboxdlib.workflows.batch_like_reviews`

Batch-like Letterboxd reviews from activity pages or review pages using sane
page-range semantics.

<details class="public-api-uses" open markdown="1">
<summary>Public API uses</summary>

start_page: first page/fragment to process, 1-based
stop_page: last page/fragment to process, inclusive; None means until exhausted
like_count: number of newly created likes to perform; None means no like cap
interval: fixed seconds or a (min, max) range between review-like requests

</details>

<details class="convenience-wrappers" open markdown="1">
<summary>Convenience wrappers</summary>

like_num_reviews(...)
like_page_range_reviews(...)
like_until_liked_reviews(...)

</details>

<details class="multi-source-scheduling" open markdown="1">
<summary>Multi-source scheduling</summary>

batch_like_reviews_from_urls(...)

</details>

Compact activity review-reference rows are deliberately ignored. Only embedded
/full ReviewActivity rows from activity pages are considered.

**Classes:**

- [**BatchLikeResult**](#lboxdlib.workflows.batch_like_reviews.BatchLikeResult) – 
- [**MultiSourceBatchLikeResult**](#lboxdlib.workflows.batch_like_reviews.MultiSourceBatchLikeResult) – Aggregate outcome with individual results in input URL order.
- [**ReviewLikeCandidate**](#lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate) – Normalized candidate for setting a review/viewing like state.
- [**ReviewLikeFailure**](#lboxdlib.workflows.batch_like_reviews.ReviewLikeFailure) – 

**Functions:**

- [**batch_like_reviews**](#lboxdlib.workflows.batch_like_reviews.batch_like_reviews) – Batch-like reviews from a Letterboxd activity or review URL.
- [**batch_like_reviews_from_urls**](#lboxdlib.workflows.batch_like_reviews.batch_like_reviews_from_urls) – Like reviews in pseudo-random batches drawn from multiple source URLs.
- [**detect_source_kind**](#lboxdlib.workflows.batch_like_reviews.detect_source_kind) – 
- [**iter_activity_review_candidates**](#lboxdlib.workflows.batch_like_reviews.iter_activity_review_candidates) – Yield embedded/full ReviewActivity candidates page by page.
- [**iter_review_page_candidates**](#lboxdlib.workflows.batch_like_reviews.iter_review_page_candidates) – Yield review-page candidates with definitive signed-in like state.
- [**like_num_reviews**](#lboxdlib.workflows.batch_like_reviews.like_num_reviews) – Create ``count`` new review likes, or stop when the source is exhausted.
- [**like_page_range_reviews**](#lboxdlib.workflows.batch_like_reviews.like_page_range_reviews) – Like eligible reviews from an inclusive page range.
- [**like_until_liked_reviews**](#lboxdlib.workflows.batch_like_reviews.like_until_liked_reviews) – Like reviews until a run of already-liked reviews suggests overlap.

##### `lboxdlib.workflows.batch_like_reviews.BatchLikeResult`

```python
BatchLikeResult(url, source, start_page, stop_page, like_count, interval=0.0, min_rating=None, max_rating=None, pages_scanned=0, candidates_seen=0, skipped_own_reviews=0, skipped_already_liked=0, skipped_unrated=0, skipped_below_min_rating=0, skipped_above_max_rating=0, skipped_missing_target=0, like_attempts=0, liked=0, failures=list(), stop_reason=None)
```

**Functions:**

- [**to_dict**](#lboxdlib.workflows.batch_like_reviews.BatchLikeResult.to_dict) – 
- [**to_json**](#lboxdlib.workflows.batch_like_reviews.BatchLikeResult.to_json) – 

**Attributes:**

- [**candidates_seen**](#lboxdlib.workflows.batch_like_reviews.BatchLikeResult.candidates_seen) (<code>[int](#int)</code>) – 
- [**failures**](#lboxdlib.workflows.batch_like_reviews.BatchLikeResult.failures) (<code>[list](#list)[[ReviewLikeFailure](#lboxdlib.workflows.batch_like_reviews.ReviewLikeFailure)]</code>) – 
- [**interval**](#lboxdlib.workflows.batch_like_reviews.BatchLikeResult.interval) (<code>[Interval](#lboxdlib.workflows.batch_like_reviews.Interval)</code>) – 
- [**like_attempts**](#lboxdlib.workflows.batch_like_reviews.BatchLikeResult.like_attempts) (<code>[int](#int)</code>) – 
- [**like_count**](#lboxdlib.workflows.batch_like_reviews.BatchLikeResult.like_count) (<code>[int](#int) | None</code>) – 
- [**liked**](#lboxdlib.workflows.batch_like_reviews.BatchLikeResult.liked) (<code>[int](#int)</code>) – 
- [**max_rating**](#lboxdlib.workflows.batch_like_reviews.BatchLikeResult.max_rating) (<code>[float](#float) | None</code>) – 
- [**min_rating**](#lboxdlib.workflows.batch_like_reviews.BatchLikeResult.min_rating) (<code>[float](#float) | None</code>) – 
- [**pages_scanned**](#lboxdlib.workflows.batch_like_reviews.BatchLikeResult.pages_scanned) (<code>[int](#int)</code>) – 
- [**skipped_above_max_rating**](#lboxdlib.workflows.batch_like_reviews.BatchLikeResult.skipped_above_max_rating) (<code>[int](#int)</code>) – 
- [**skipped_already_liked**](#lboxdlib.workflows.batch_like_reviews.BatchLikeResult.skipped_already_liked) (<code>[int](#int)</code>) – 
- [**skipped_below_min_rating**](#lboxdlib.workflows.batch_like_reviews.BatchLikeResult.skipped_below_min_rating) (<code>[int](#int)</code>) – 
- [**skipped_missing_target**](#lboxdlib.workflows.batch_like_reviews.BatchLikeResult.skipped_missing_target) (<code>[int](#int)</code>) – 
- [**skipped_own_reviews**](#lboxdlib.workflows.batch_like_reviews.BatchLikeResult.skipped_own_reviews) (<code>[int](#int)</code>) – 
- [**skipped_unrated**](#lboxdlib.workflows.batch_like_reviews.BatchLikeResult.skipped_unrated) (<code>[int](#int)</code>) – 
- [**source**](#lboxdlib.workflows.batch_like_reviews.BatchLikeResult.source) (<code>[SourceKind](#lboxdlib.workflows.batch_like_reviews.SourceKind)</code>) – 
- [**start_page**](#lboxdlib.workflows.batch_like_reviews.BatchLikeResult.start_page) (<code>[int](#int)</code>) – 
- [**stop_page**](#lboxdlib.workflows.batch_like_reviews.BatchLikeResult.stop_page) (<code>[int](#int) | None</code>) – 
- [**stop_reason**](#lboxdlib.workflows.batch_like_reviews.BatchLikeResult.stop_reason) (<code>[StopReason](#lboxdlib.workflows.batch_like_reviews.StopReason) | None</code>) – 
- [**url**](#lboxdlib.workflows.batch_like_reviews.BatchLikeResult.url) (<code>[str](#str)</code>) – 

###### `lboxdlib.workflows.batch_like_reviews.BatchLikeResult.candidates_seen`

```python
candidates_seen: int = 0
```

###### `lboxdlib.workflows.batch_like_reviews.BatchLikeResult.failures`

```python
failures: list[ReviewLikeFailure] = field(default_factory=list)
```

###### `lboxdlib.workflows.batch_like_reviews.BatchLikeResult.interval`

```python
interval: Interval = 0.0
```

###### `lboxdlib.workflows.batch_like_reviews.BatchLikeResult.like_attempts`

```python
like_attempts: int = 0
```

###### `lboxdlib.workflows.batch_like_reviews.BatchLikeResult.like_count`

```python
like_count: int | None
```

###### `lboxdlib.workflows.batch_like_reviews.BatchLikeResult.liked`

```python
liked: int = 0
```

###### `lboxdlib.workflows.batch_like_reviews.BatchLikeResult.max_rating`

```python
max_rating: float | None = None
```

###### `lboxdlib.workflows.batch_like_reviews.BatchLikeResult.min_rating`

```python
min_rating: float | None = None
```

###### `lboxdlib.workflows.batch_like_reviews.BatchLikeResult.pages_scanned`

```python
pages_scanned: int = 0
```

###### `lboxdlib.workflows.batch_like_reviews.BatchLikeResult.skipped_above_max_rating`

```python
skipped_above_max_rating: int = 0
```

###### `lboxdlib.workflows.batch_like_reviews.BatchLikeResult.skipped_already_liked`

```python
skipped_already_liked: int = 0
```

###### `lboxdlib.workflows.batch_like_reviews.BatchLikeResult.skipped_below_min_rating`

```python
skipped_below_min_rating: int = 0
```

###### `lboxdlib.workflows.batch_like_reviews.BatchLikeResult.skipped_missing_target`

```python
skipped_missing_target: int = 0
```

###### `lboxdlib.workflows.batch_like_reviews.BatchLikeResult.skipped_own_reviews`

```python
skipped_own_reviews: int = 0
```

###### `lboxdlib.workflows.batch_like_reviews.BatchLikeResult.skipped_unrated`

```python
skipped_unrated: int = 0
```

###### `lboxdlib.workflows.batch_like_reviews.BatchLikeResult.source`

```python
source: SourceKind
```

###### `lboxdlib.workflows.batch_like_reviews.BatchLikeResult.start_page`

```python
start_page: int
```

###### `lboxdlib.workflows.batch_like_reviews.BatchLikeResult.stop_page`

```python
stop_page: int | None
```

###### `lboxdlib.workflows.batch_like_reviews.BatchLikeResult.stop_reason`

```python
stop_reason: StopReason | None = None
```

###### `lboxdlib.workflows.batch_like_reviews.BatchLikeResult.to_dict`

```python
to_dict()
```

###### `lboxdlib.workflows.batch_like_reviews.BatchLikeResult.to_json`

```python
to_json(*, indent=2)
```

###### `lboxdlib.workflows.batch_like_reviews.BatchLikeResult.url`

```python
url: str
```

##### `lboxdlib.workflows.batch_like_reviews.MultiSourceBatchLikeResult`

```python
MultiSourceBatchLikeResult(source_results, like_count, min_batch_size, max_batch_size, seed, stop_reason=None)
```

Aggregate outcome with individual results in input URL order.

A source's ``stop_reason`` remains ``None`` when the overall run stops
before that source is exhausted. Its ``like_count`` is uncapped; the cap
on this result applies across all sources.

**Functions:**

- [**to_dict**](#lboxdlib.workflows.batch_like_reviews.MultiSourceBatchLikeResult.to_dict) – 
- [**to_json**](#lboxdlib.workflows.batch_like_reviews.MultiSourceBatchLikeResult.to_json) – 

**Attributes:**

- [**failures**](#lboxdlib.workflows.batch_like_reviews.MultiSourceBatchLikeResult.failures) (<code>[list](#list)[[ReviewLikeFailure](#lboxdlib.workflows.batch_like_reviews.ReviewLikeFailure)]</code>) – 
- [**like_attempts**](#lboxdlib.workflows.batch_like_reviews.MultiSourceBatchLikeResult.like_attempts) (<code>[int](#int)</code>) – 
- [**like_count**](#lboxdlib.workflows.batch_like_reviews.MultiSourceBatchLikeResult.like_count) (<code>[int](#int) | None</code>) – 
- [**liked**](#lboxdlib.workflows.batch_like_reviews.MultiSourceBatchLikeResult.liked) (<code>[int](#int)</code>) – 
- [**max_batch_size**](#lboxdlib.workflows.batch_like_reviews.MultiSourceBatchLikeResult.max_batch_size) (<code>[int](#int)</code>) – 
- [**min_batch_size**](#lboxdlib.workflows.batch_like_reviews.MultiSourceBatchLikeResult.min_batch_size) (<code>[int](#int)</code>) – 
- [**pages_scanned**](#lboxdlib.workflows.batch_like_reviews.MultiSourceBatchLikeResult.pages_scanned) (<code>[int](#int)</code>) – 
- [**seed**](#lboxdlib.workflows.batch_like_reviews.MultiSourceBatchLikeResult.seed) (<code>[int](#int) | None</code>) – 
- [**source_results**](#lboxdlib.workflows.batch_like_reviews.MultiSourceBatchLikeResult.source_results) (<code>[list](#list)[[BatchLikeResult](#lboxdlib.workflows.batch_like_reviews.BatchLikeResult)]</code>) – 
- [**stop_reason**](#lboxdlib.workflows.batch_like_reviews.MultiSourceBatchLikeResult.stop_reason) (<code>[Literal](#typing.Literal)['like_count_reached', 'rate_limited', 'authentication_failed', 'sources_exhausted'] | None</code>) – 

###### `lboxdlib.workflows.batch_like_reviews.MultiSourceBatchLikeResult.failures`

```python
failures: list[ReviewLikeFailure]
```

###### `lboxdlib.workflows.batch_like_reviews.MultiSourceBatchLikeResult.like_attempts`

```python
like_attempts: int
```

###### `lboxdlib.workflows.batch_like_reviews.MultiSourceBatchLikeResult.like_count`

```python
like_count: int | None
```

###### `lboxdlib.workflows.batch_like_reviews.MultiSourceBatchLikeResult.liked`

```python
liked: int
```

###### `lboxdlib.workflows.batch_like_reviews.MultiSourceBatchLikeResult.max_batch_size`

```python
max_batch_size: int
```

###### `lboxdlib.workflows.batch_like_reviews.MultiSourceBatchLikeResult.min_batch_size`

```python
min_batch_size: int
```

###### `lboxdlib.workflows.batch_like_reviews.MultiSourceBatchLikeResult.pages_scanned`

```python
pages_scanned: int
```

###### `lboxdlib.workflows.batch_like_reviews.MultiSourceBatchLikeResult.seed`

```python
seed: int | None
```

###### `lboxdlib.workflows.batch_like_reviews.MultiSourceBatchLikeResult.source_results`

```python
source_results: list[BatchLikeResult]
```

###### `lboxdlib.workflows.batch_like_reviews.MultiSourceBatchLikeResult.stop_reason`

```python
stop_reason: Literal['like_count_reached', 'rate_limited', 'authentication_failed', 'sources_exhausted'] | None = None
```

###### `lboxdlib.workflows.batch_like_reviews.MultiSourceBatchLikeResult.to_dict`

```python
to_dict()
```

###### `lboxdlib.workflows.batch_like_reviews.MultiSourceBatchLikeResult.to_json`

```python
to_json(*, indent=2)
```

##### `lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate`

```python
ReviewLikeCandidate(source, source_url, page_number, owner=None, film_slug=None, review_url=None, viewing_uid=None, viewing_id=None, rating=None, already_liked=None, raw_type=None)
```

Normalized candidate for setting a review/viewing like state.

**Attributes:**

- [**already_liked**](#lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate.already_liked) (<code>[bool](#bool) | None</code>) – 
- [**film_slug**](#lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate.film_slug) (<code>[str](#str) | None</code>) – 
- [**owner**](#lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate.owner) (<code>[str](#str) | None</code>) – 
- [**page_number**](#lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate.page_number) (<code>[int](#int)</code>) – 
- [**rating**](#lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate.rating) (<code>[float](#float) | None</code>) – 
- [**raw_type**](#lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate.raw_type) (<code>[str](#str) | None</code>) – 
- [**review_url**](#lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate.review_url) (<code>[str](#str) | None</code>) – 
- [**source**](#lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate.source) (<code>[SourceKind](#lboxdlib.workflows.batch_like_reviews.SourceKind)</code>) – 
- [**source_url**](#lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate.source_url) (<code>[str](#str)</code>) – 
- [**target**](#lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate.target) (<code>[int](#int) | [str](#str)</code>) – Return the best target accepted by lboxdlib.actions.likes.like_review.
- [**viewing_id**](#lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate.viewing_id) (<code>[int](#int) | None</code>) – 
- [**viewing_uid**](#lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate.viewing_uid) (<code>[str](#str) | None</code>) – 

###### `lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate.already_liked`

```python
already_liked: bool | None = None
```

###### `lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate.film_slug`

```python
film_slug: str | None = None
```

###### `lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate.owner`

```python
owner: str | None = None
```

###### `lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate.page_number`

```python
page_number: int
```

###### `lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate.rating`

```python
rating: float | None = None
```

###### `lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate.raw_type`

```python
raw_type: str | None = None
```

###### `lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate.review_url`

```python
review_url: str | None = None
```

###### `lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate.source`

```python
source: SourceKind
```

###### `lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate.source_url`

```python
source_url: str
```

###### `lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate.target`

```python
target: int | str
```

Return the best target accepted by lboxdlib.actions.likes.like_review.

###### `lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate.viewing_id`

```python
viewing_id: int | None = None
```

###### `lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate.viewing_uid`

```python
viewing_uid: str | None = None
```

##### `lboxdlib.workflows.batch_like_reviews.ReviewLikeFailure`

```python
ReviewLikeFailure(candidate, error_type, error, page_number=None, url=None)
```

**Attributes:**

- [**candidate**](#lboxdlib.workflows.batch_like_reviews.ReviewLikeFailure.candidate) (<code>[ReviewLikeCandidate](#lboxdlib.workflows.batch_like_reviews.ReviewLikeCandidate) | None</code>) – 
- [**error**](#lboxdlib.workflows.batch_like_reviews.ReviewLikeFailure.error) (<code>[str](#str)</code>) – 
- [**error_type**](#lboxdlib.workflows.batch_like_reviews.ReviewLikeFailure.error_type) (<code>[str](#str)</code>) – 
- [**page_number**](#lboxdlib.workflows.batch_like_reviews.ReviewLikeFailure.page_number) (<code>[int](#int) | None</code>) – 
- [**url**](#lboxdlib.workflows.batch_like_reviews.ReviewLikeFailure.url) (<code>[str](#str) | None</code>) – 

###### `lboxdlib.workflows.batch_like_reviews.ReviewLikeFailure.candidate`

```python
candidate: ReviewLikeCandidate | None
```

###### `lboxdlib.workflows.batch_like_reviews.ReviewLikeFailure.error`

```python
error: str
```

###### `lboxdlib.workflows.batch_like_reviews.ReviewLikeFailure.error_type`

```python
error_type: str
```

###### `lboxdlib.workflows.batch_like_reviews.ReviewLikeFailure.page_number`

```python
page_number: int | None = None
```

###### `lboxdlib.workflows.batch_like_reviews.ReviewLikeFailure.url`

```python
url: str | None = None
```

##### `lboxdlib.workflows.batch_like_reviews.batch_like_reviews`

```python
batch_like_reviews(session, *, url=DEFAULT_ACTIVITY_URL, start_page=1, stop_page=None, like_count=None, verbose=False, dry_run=False, interval=15.0, min_rating=None, max_rating=None, stop_after_consecutive_already_liked=None, sleep_after_attempts=None, sleep_time=None, retry_attempts=3, retry_backoff_seconds=2.0)
```

Batch-like reviews from a Letterboxd activity or review URL.

**Parameters:**

- **session** (<code>[Any](#typing.Any)</code>) – A signed-in curl_cffi/requests-like Letterboxd session.
- **url** (<code>[str](#str)</code>) – Starting URL. Defaults to ``https://letterboxd.com/activity/``.
- **start_page** (<code>[int](#int)</code>) – First page/fragment to process, 1-based.
- **stop_page** (<code>[int](#int) | None</code>) – Last page/fragment to process, inclusive. ``None`` means
continue until no more pages or another stop condition.
- **like_count** (<code>[int](#int) | None</code>) – Number of newly created review likes to perform. Reviews
already liked before the run and failed requests do not count.
``None`` means no like-count cap.
- **verbose** (<code>[bool](#bool)</code>) – Print progress while scanning.
- **dry_run** (<code>[bool](#bool)</code>) – Discover candidates and stop points, but do not POST likes.
- **interval** (<code>[Interval](#lboxdlib.workflows.batch_like_reviews.Interval)</code>) – Minimum number of seconds after a successful review like
before beginning the next like candidate. A ``(min, max)`` pair
samples one delay for each successful gap. ``0`` disables interval
throttling. The first request is immediate, retries use only
``retry_backoff_seconds``, and no unnecessary trailing sleep occurs
after the final like.
- **min_rating** (<code>[float](#float) | None</code>) – Inclusive minimum reviewer rating from 0.5 to 5.0 in
half-star increments. ``None`` means no lower bound.
- **max_rating** (<code>[float](#float) | None</code>) – Inclusive maximum reviewer rating from 0.5 to 5.0 in
half-star increments. ``None`` means no upper bound.
- **stop_after_consecutive_already_liked** (<code>[int](#int) | None</code>) – Stop after this many consecutive
candidates are already liked. Activity and review-page candidates
both have their liked-by-me state hydrated before processing.
- **sleep_after_attempts** (<code>[int](#int) | None</code>) – Deprecated compatibility control. When explicitly
supplied with ``sleep_time`` and ``interval=0``, sleep after each
requested number of successful likes.
- **sleep_time** (<code>[float](#float) | None</code>) – Deprecated compatibility sleep duration paired with
``sleep_after_attempts``.
- **retry_attempts** (<code>[int](#int)</code>) – Attempts for transient HTTP failures. Confirmed rate
limits and authentication failures stop the batch immediately and
are not retried.
- **retry_backoff_seconds** (<code>[float](#float)</code>) – Backoff multiplier for retryable failures.

<details class="notes" open markdown="1">
<summary>Notes</summary>

Compact activity review-reference rows are intentionally ignored.
Review-page candidates are batch-hydrated through Letterboxd metadata
before any like request, so only newly created likes count toward
``like_count``.

</details>

##### `lboxdlib.workflows.batch_like_reviews.batch_like_reviews_from_urls`

```python
batch_like_reviews_from_urls(session, *, urls, like_count=None, min_batch_size=1, max_batch_size=5, seed=None, start_page=1, stop_page=None, verbose=False, dry_run=False, interval=15.0, min_rating=None, max_rating=None, stop_after_consecutive_already_liked=None, retry_attempts=3, retry_backoff_seconds=2.0)
```

Like reviews in pseudo-random batches drawn from multiple source URLs.

Each turn chooses an active source uniformly at random, excluding the last
chosen source while another is available, then creates a random number of
new likes between ``min_batch_size`` and ``max_batch_size`` (inclusive).
Skips and failures do not consume this quota. Each source resumes at its
next candidate on subsequent turns, preserving page order and pagination
cursors without fetching earlier pages again.

``like_count`` caps new likes across the entire run. ``None`` processes all
sources to exhaustion. ``start_page`` and ``stop_page`` apply independently
to every source. Activity and review-page URLs may be mixed; duplicate
normalized URLs are removed while preserving input order. ``urls`` must be
a nonempty iterable of nonblank URL strings, not a single string.

``seed`` initializes a private random generator for repeatable source and
batch-size selection given the same candidates and request outcomes. It
does not change Python's global random state. The default is unseeded.

Rating filters, own-review skipping, liked-state hydration, and retries
follow ``batch_like_reviews``. A shared ``interval`` applies once between
successful review likes, including across source changes. Retries use the
separate retry backoff and do not draw another interval. Already-liked
reviews and reviews liked earlier in this run are skipped, including in
``dry_run`` mode. Dry runs count proposed likes but never submit them.

A confirmed rate limit or authentication failure stops the whole run.
Other fetch errors retire only the affected source; other like failures
are recorded and scanning continues. The consecutive-already-liked stop
condition, when supplied, applies independently to each source.

Returns aggregate counts and per-source ``BatchLikeResult`` objects in
normalized input order. A turn may be shorter than its chosen size when a
source stops or the global like cap is reached.

##### `lboxdlib.workflows.batch_like_reviews.detect_source_kind`

```python
detect_source_kind(url)
```

##### `lboxdlib.workflows.batch_like_reviews.iter_activity_review_candidates`

```python
iter_activity_review_candidates(session, url, *, start_page=1, stop_page=None, verbose=False, retry_attempts=3, retry_backoff_seconds=2.0)
```

Yield embedded/full ReviewActivity candidates page by page.

Activity pagination is cursor-based. This version is deliberately defensive:

- For signed-in /activity/, it uses the AJAX endpoint from page 1 so review
  like automation can apply the browser-observed review-ish filters.
- For member activity URLs, it first tries the visible page. If that page
  contains real activity rows, those rows are page 1 and the AJAX cursor
  starts after the last visible row.
- If the visible page is only a shell and contains no activity rows, page 1
  falls back to the AJAX endpoint with no ``after`` cursor.
- Page 2+ always uses the AJAX endpoint with the last real row's
  ``data-activity-id`` as ``after``.

Compact ReviewReferenceActivity rows are intentionally ignored. Only full
embedded ReviewActivity rows are yielded as candidates.

##### `lboxdlib.workflows.batch_like_reviews.iter_review_page_candidates`

```python
iter_review_page_candidates(session, url, *, start_page=1, stop_page=None, verbose=False, retry_attempts=3, retry_backoff_seconds=2.0)
```

Yield review-page candidates with definitive signed-in like state.

Each page's viewing identifiers are sent to Letterboxd's metadata endpoint
before the candidates are yielded. A requested viewing returned in ``liked``
is already liked; every requested viewing absent from ``liked`` is unliked.

##### `lboxdlib.workflows.batch_like_reviews.like_num_reviews`

```python
like_num_reviews(session, *, count, url=DEFAULT_ACTIVITY_URL, start_page=1, stop_page=None, verbose=False, dry_run=False, interval=0.0, min_rating=None, max_rating=None, retry_attempts=3, retry_backoff_seconds=2.0)
```

Create ``count`` new review likes, or stop when the source is exhausted.

##### `lboxdlib.workflows.batch_like_reviews.like_page_range_reviews`

```python
like_page_range_reviews(session, *, url, start_page, stop_page, like_count=None, verbose=False, dry_run=False, interval=0.0, min_rating=None, max_rating=None, retry_attempts=3, retry_backoff_seconds=2.0)
```

Like eligible reviews from an inclusive page range.

##### `lboxdlib.workflows.batch_like_reviews.like_until_liked_reviews`

```python
like_until_liked_reviews(session, *, url=DEFAULT_ACTIVITY_URL, start_page=1, stop_page=None, consecutive_already_liked=3, like_count=None, verbose=False, dry_run=False, interval=0.0, min_rating=None, max_rating=None, retry_attempts=3, retry_backoff_seconds=2.0)
```

Like reviews until a run of already-liked reviews suggests overlap.

Both activity and review-page candidates have their current review-like state
hydrated before processing.

#### `lboxdlib.workflows.batch_like_reviews_from_urls`

```python
batch_like_reviews_from_urls(session, *, urls, like_count=None, min_batch_size=1, max_batch_size=5, seed=None, start_page=1, stop_page=None, verbose=False, dry_run=False, interval=15.0, min_rating=None, max_rating=None, stop_after_consecutive_already_liked=None, retry_attempts=3, retry_backoff_seconds=2.0)
```

Like reviews in pseudo-random batches drawn from multiple source URLs.

Each turn chooses an active source uniformly at random, excluding the last
chosen source while another is available, then creates a random number of
new likes between ``min_batch_size`` and ``max_batch_size`` (inclusive).
Skips and failures do not consume this quota. Each source resumes at its
next candidate on subsequent turns, preserving page order and pagination
cursors without fetching earlier pages again.

``like_count`` caps new likes across the entire run. ``None`` processes all
sources to exhaustion. ``start_page`` and ``stop_page`` apply independently
to every source. Activity and review-page URLs may be mixed; duplicate
normalized URLs are removed while preserving input order. ``urls`` must be
a nonempty iterable of nonblank URL strings, not a single string.

``seed`` initializes a private random generator for repeatable source and
batch-size selection given the same candidates and request outcomes. It
does not change Python's global random state. The default is unseeded.

Rating filters, own-review skipping, liked-state hydration, and retries
follow ``batch_like_reviews``. A shared ``interval`` applies once between
successful review likes, including across source changes. Retries use the
separate retry backoff and do not draw another interval. Already-liked
reviews and reviews liked earlier in this run are skipped, including in
``dry_run`` mode. Dry runs count proposed likes but never submit them.

A confirmed rate limit or authentication failure stops the whole run.
Other fetch errors retire only the affected source; other like failures
are recorded and scanning continues. The consecutive-already-liked stop
condition, when supplied, applies independently to each source.

Returns aggregate counts and per-source ``BatchLikeResult`` objects in
normalized input order. A turn may be shorter than its chosen size when a
source stops or the global like cap is reached.

#### `lboxdlib.workflows.compare_two_lists`

```python
compare_two_lists(session, url1, url2, user=None, enrich=False, *, max_pages=None, timeout=30, verbose=True, generator_list_slug='generator', cleanup=True, omdb_plot=False, omdb_api_key=None, omdb_cache=Path('omdb_plot_cache.json'))
```

Fetch all films from two Letterboxd URLs and compare them.

#### `lboxdlib.workflows.enrich_films_with_omdb_plots`

```python
enrich_films_with_omdb_plots(films, *, api_key, cache_path=None, verbose=True)
```

Add full OMDb plots to FilmSummary records in place.

This requires hydrated FilmSummary records with imdb_id available through
their links.

#### `lboxdlib.workflows.fetch_all_films`

```python
fetch_all_films(session, url, user=None, enrich=False, *, max_pages=None, timeout=30, verbose=True, generator_list_slug='generator', cleanup=True, omdb_plot=False, omdb_api_key=None, omdb_cache=Path('omdb_plot_cache.json'))
```

Fetch FilmSummary records from a Letterboxd URL.

<details class="if-enrich-is-false" open markdown="1">
<summary>If enrich is False</summary>

Returns incomplete FilmSummary records parsed from LazyPoster DOM nodes.

</details>

<details class="if-enrich-is-true" open markdown="1">
<summary>If enrich is True</summary>

Fetches bare film lids from the listing page, then hydrates them through
FilmHydrator/ListManager using the generator list.

</details>

<details class="if-omdb_plot-is-true" open markdown="1">
<summary>If omdb_plot is True</summary>

Adds full OMDb plots to hydrated FilmSummary records using imdb_id.

</details>

timeout is retained for CLI/API compatibility, but page_handling currently
does not accept timeout.

#### `lboxdlib.workflows.fetch_film_recommendations`

```python
fetch_film_recommendations(session, slug, *, verbose=False)
```

Fetch the similar, themes, and nanogenres tabs for a Letterboxd film slug.

Each key maps to the tab's poster-derived film summaries in page order.
A film that appears more than once is returned for each appearance.

#### `lboxdlib.workflows.film_recommendations`

Collect Letterboxd's recommendations for one film.

**Functions:**

- [**fetch_film_recommendations**](#lboxdlib.workflows.film_recommendations.fetch_film_recommendations) – Fetch the similar, themes, and nanogenres tabs for a Letterboxd film slug.

##### `lboxdlib.workflows.film_recommendations.fetch_film_recommendations`

```python
fetch_film_recommendations(session, slug, *, verbose=False)
```

Fetch the similar, themes, and nanogenres tabs for a Letterboxd film slug.

Each key maps to the tab's poster-derived film summaries in page order.
A film that appears more than once is returned for each appearance.

#### `lboxdlib.workflows.incoming_engagement`

Incoming-activity engagement report for Letterboxd.

<details class="purpose" open markdown="1">
<summary>Purpose</summary>

Fetch all members the signed-in user follows, then scan the signed-in
user's incoming activity stream and count how often each followed member
appears as the actor in incoming activity.

</details>

<details class="primary-public-entry-point" open markdown="1">
<summary>Primary public entry point</summary>

incoming_engagement_report(session, pages_stop=-1, ...)

</details>

Uses the canonical lboxdlib auth and fetcher APIs plus a standard
requests-like session object.

<details class="notes" open markdown="1">
<summary>Notes</summary>

The visible incoming page is fetched first:
    https://letterboxd.com/activity/incoming/

Further pages are fetched from Letterboxd's activity AJAX pagination route.
The expected route is:
    /ajax/activity-pagination/{viewer}/incoming/

A fallback route is included for safety:
    /ajax/activity-pagination/{viewer}/
    with incomingActivity=true

Counts are actor-based: each activity row contributes one count to the
user represented by the row's actor/avatar/summary link.

</details>

**Classes:**

- [**FollowedUserIncomingCount**](#lboxdlib.workflows.incoming_engagement.FollowedUserIncomingCount) – Incoming-activity count for one user the viewer follows.
- [**IncomingActivityActor**](#lboxdlib.workflows.incoming_engagement.IncomingActivityActor) – One actor occurrence parsed from an incoming activity row.
- [**IncomingEngagementReport**](#lboxdlib.workflows.incoming_engagement.IncomingEngagementReport) – Result object returned by incoming_engagement_report().

**Functions:**

- [**extract_incoming_activity_actors**](#lboxdlib.workflows.incoming_engagement.extract_incoming_activity_actors) – Extract one actor per incoming activity row.
- [**incoming_engagement_report**](#lboxdlib.workflows.incoming_engagement.incoming_engagement_report) – Count incoming activity appearances for users the signed-in user follows.

**Attributes:**

- [**count_incoming_engagement**](#lboxdlib.workflows.incoming_engagement.count_incoming_engagement) – 
- [**following_incoming_engagement**](#lboxdlib.workflows.incoming_engagement.following_incoming_engagement) – 

##### `lboxdlib.workflows.incoming_engagement.FollowedUserIncomingCount`

```python
FollowedUserIncomingCount(slug, display_name=None, url=None, incoming_count=0, follows_viewer=None, followed_by_viewer=True, followers_count=None, following_count=None)
```

Incoming-activity count for one user the viewer follows.

**Attributes:**

- [**display_name**](#lboxdlib.workflows.incoming_engagement.FollowedUserIncomingCount.display_name) (<code>[str](#str) | None</code>) – 
- [**followed_by_viewer**](#lboxdlib.workflows.incoming_engagement.FollowedUserIncomingCount.followed_by_viewer) (<code>[bool](#bool) | None</code>) – 
- [**followers_count**](#lboxdlib.workflows.incoming_engagement.FollowedUserIncomingCount.followers_count) (<code>[int](#int) | None</code>) – 
- [**following_count**](#lboxdlib.workflows.incoming_engagement.FollowedUserIncomingCount.following_count) (<code>[int](#int) | None</code>) – 
- [**follows_viewer**](#lboxdlib.workflows.incoming_engagement.FollowedUserIncomingCount.follows_viewer) (<code>[bool](#bool) | None</code>) – 
- [**has_incoming_activity**](#lboxdlib.workflows.incoming_engagement.FollowedUserIncomingCount.has_incoming_activity) (<code>[bool](#bool)</code>) – 
- [**incoming_count**](#lboxdlib.workflows.incoming_engagement.FollowedUserIncomingCount.incoming_count) (<code>[int](#int)</code>) – 
- [**slug**](#lboxdlib.workflows.incoming_engagement.FollowedUserIncomingCount.slug) (<code>[str](#str)</code>) – 
- [**url**](#lboxdlib.workflows.incoming_engagement.FollowedUserIncomingCount.url) (<code>[str](#str) | None</code>) – 

###### `lboxdlib.workflows.incoming_engagement.FollowedUserIncomingCount.display_name`

```python
display_name: str | None = None
```

###### `lboxdlib.workflows.incoming_engagement.FollowedUserIncomingCount.followed_by_viewer`

```python
followed_by_viewer: bool | None = True
```

###### `lboxdlib.workflows.incoming_engagement.FollowedUserIncomingCount.followers_count`

```python
followers_count: int | None = None
```

###### `lboxdlib.workflows.incoming_engagement.FollowedUserIncomingCount.following_count`

```python
following_count: int | None = None
```

###### `lboxdlib.workflows.incoming_engagement.FollowedUserIncomingCount.follows_viewer`

```python
follows_viewer: bool | None = None
```

###### `lboxdlib.workflows.incoming_engagement.FollowedUserIncomingCount.has_incoming_activity`

```python
has_incoming_activity: bool
```

###### `lboxdlib.workflows.incoming_engagement.FollowedUserIncomingCount.incoming_count`

```python
incoming_count: int = 0
```

###### `lboxdlib.workflows.incoming_engagement.FollowedUserIncomingCount.slug`

```python
slug: str
```

###### `lboxdlib.workflows.incoming_engagement.FollowedUserIncomingCount.url`

```python
url: str | None = None
```

##### `lboxdlib.workflows.incoming_engagement.IncomingActivityActor`

```python
IncomingActivityActor(slug, display_name=None, url=None, activity_id=None, activity_kind=None, activity_text=None, datetime=None)
```

One actor occurrence parsed from an incoming activity row.

**Attributes:**

- [**activity_id**](#lboxdlib.workflows.incoming_engagement.IncomingActivityActor.activity_id) (<code>[str](#str) | None</code>) – 
- [**activity_kind**](#lboxdlib.workflows.incoming_engagement.IncomingActivityActor.activity_kind) (<code>[str](#str) | None</code>) – 
- [**activity_text**](#lboxdlib.workflows.incoming_engagement.IncomingActivityActor.activity_text) (<code>[str](#str) | None</code>) – 
- [**datetime**](#lboxdlib.workflows.incoming_engagement.IncomingActivityActor.datetime) (<code>[str](#str) | None</code>) – 
- [**display_name**](#lboxdlib.workflows.incoming_engagement.IncomingActivityActor.display_name) (<code>[str](#str) | None</code>) – 
- [**slug**](#lboxdlib.workflows.incoming_engagement.IncomingActivityActor.slug) (<code>[str](#str)</code>) – 
- [**url**](#lboxdlib.workflows.incoming_engagement.IncomingActivityActor.url) (<code>[str](#str) | None</code>) – 

###### `lboxdlib.workflows.incoming_engagement.IncomingActivityActor.activity_id`

```python
activity_id: str | None = None
```

###### `lboxdlib.workflows.incoming_engagement.IncomingActivityActor.activity_kind`

```python
activity_kind: str | None = None
```

###### `lboxdlib.workflows.incoming_engagement.IncomingActivityActor.activity_text`

```python
activity_text: str | None = None
```

###### `lboxdlib.workflows.incoming_engagement.IncomingActivityActor.datetime`

```python
datetime: str | None = None
```

###### `lboxdlib.workflows.incoming_engagement.IncomingActivityActor.display_name`

```python
display_name: str | None = None
```

###### `lboxdlib.workflows.incoming_engagement.IncomingActivityActor.slug`

```python
slug: str
```

###### `lboxdlib.workflows.incoming_engagement.IncomingActivityActor.url`

```python
url: str | None = None
```

##### `lboxdlib.workflows.incoming_engagement.IncomingEngagementReport`

```python
IncomingEngagementReport(viewer, following_url, incoming_url=INCOMING_ACTIVITY_URL, following_pages_stop=-1, incoming_pages_stop=-1, following_count=0, incoming_pages_scanned=0, incoming_rows_seen=0, incoming_actor_occurrences=0, followed_actor_occurrences=0, users=list(), non_engagers=list(), unknown_or_external_actors=dict(), fetch_failures=list(), stop_reason=None)
```

Result object returned by incoming_engagement_report().

**Functions:**

- [**sorted_non_engagers**](#lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.sorted_non_engagers) – 
- [**sorted_users**](#lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.sorted_users) – 
- [**summary**](#lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.summary) – 
- [**to_dict**](#lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.to_dict) – 
- [**to_json**](#lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.to_json) – 
- [**write_csv**](#lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.write_csv) – 

**Attributes:**

- [**fetch_failures**](#lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.fetch_failures) (<code>[list](#list)[[str](#str)]</code>) – 
- [**followed_actor_occurrences**](#lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.followed_actor_occurrences) (<code>[int](#int)</code>) – 
- [**following_count**](#lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.following_count) (<code>[int](#int)</code>) – 
- [**following_pages_stop**](#lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.following_pages_stop) (<code>[int](#int)</code>) – 
- [**following_url**](#lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.following_url) (<code>[str](#str)</code>) – 
- [**incoming_actor_occurrences**](#lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.incoming_actor_occurrences) (<code>[int](#int)</code>) – 
- [**incoming_pages_scanned**](#lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.incoming_pages_scanned) (<code>[int](#int)</code>) – 
- [**incoming_pages_stop**](#lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.incoming_pages_stop) (<code>[int](#int)</code>) – 
- [**incoming_rows_seen**](#lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.incoming_rows_seen) (<code>[int](#int)</code>) – 
- [**incoming_url**](#lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.incoming_url) (<code>[str](#str)</code>) – 
- [**non_engagers**](#lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.non_engagers) (<code>[list](#list)[[FollowedUserIncomingCount](#lboxdlib.workflows.incoming_engagement.FollowedUserIncomingCount)]</code>) – 
- [**stop_reason**](#lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.stop_reason) (<code>[str](#str) | None</code>) – 
- [**unknown_or_external_actors**](#lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.unknown_or_external_actors) (<code>[dict](#dict)[[str](#str), [int](#int)]</code>) – 
- [**users**](#lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.users) (<code>[list](#list)[[FollowedUserIncomingCount](#lboxdlib.workflows.incoming_engagement.FollowedUserIncomingCount)]</code>) – 
- [**viewer**](#lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.viewer) (<code>[str](#str)</code>) – 

###### `lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.fetch_failures`

```python
fetch_failures: list[str] = field(default_factory=list)
```

###### `lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.followed_actor_occurrences`

```python
followed_actor_occurrences: int = 0
```

###### `lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.following_count`

```python
following_count: int = 0
```

###### `lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.following_pages_stop`

```python
following_pages_stop: int = -1
```

###### `lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.following_url`

```python
following_url: str
```

###### `lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.incoming_actor_occurrences`

```python
incoming_actor_occurrences: int = 0
```

###### `lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.incoming_pages_scanned`

```python
incoming_pages_scanned: int = 0
```

###### `lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.incoming_pages_stop`

```python
incoming_pages_stop: int = -1
```

###### `lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.incoming_rows_seen`

```python
incoming_rows_seen: int = 0
```

###### `lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.incoming_url`

```python
incoming_url: str = INCOMING_ACTIVITY_URL
```

###### `lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.non_engagers`

```python
non_engagers: list[FollowedUserIncomingCount] = field(default_factory=list)
```

###### `lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.sorted_non_engagers`

```python
sorted_non_engagers()
```

###### `lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.sorted_users`

```python
sorted_users(*, reverse=True)
```

###### `lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.stop_reason`

```python
stop_reason: str | None = None
```

###### `lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.summary`

```python
summary()
```

###### `lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.to_dict`

```python
to_dict()
```

###### `lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.to_json`

```python
to_json(*, indent=2)
```

###### `lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.unknown_or_external_actors`

```python
unknown_or_external_actors: dict[str, int] = field(default_factory=dict)
```

###### `lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.users`

```python
users: list[FollowedUserIncomingCount] = field(default_factory=list)
```

###### `lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.viewer`

```python
viewer: str
```

###### `lboxdlib.workflows.incoming_engagement.IncomingEngagementReport.write_csv`

```python
write_csv(path, *, include_zeroes=True)
```

##### `lboxdlib.workflows.incoming_engagement.count_incoming_engagement`

```python
count_incoming_engagement = incoming_engagement_report
```

##### `lboxdlib.workflows.incoming_engagement.extract_incoming_activity_actors`

```python
extract_incoming_activity_actors(html)
```

Extract one actor per incoming activity row.

The actor is the member represented by the row's avatar/name link. Rows
without a member slug are ignored.

##### `lboxdlib.workflows.incoming_engagement.following_incoming_engagement`

```python
following_incoming_engagement = incoming_engagement_report
```

##### `lboxdlib.workflows.incoming_engagement.incoming_engagement_report`

```python
incoming_engagement_report(session, *, pages_stop=-1, following_pages_stop=-1, start_page=1, retry_attempts=3, retry_backoff_seconds=2.0, verbose=False)
```

Count incoming activity appearances for users the signed-in user follows.

**Parameters:**

- **session** (<code>[Any](#typing.Any)</code>) – 
Signed-in curl_cffi / requests-like Letterboxd session.
- **pages_stop** (<code>[int](#int)</code>) – 
Number of incoming activity pages/fragments to scan. ``-1`` means
continue until there are no more incoming activity rows.
- **following_pages_stop** (<code>[int](#int)</code>) – 
Number of following pages to fetch. ``-1`` means all pages.
- **start_page** (<code>[int](#int)</code>) – 
Incoming activity page number to begin counting from. Normally 1.
The first visible page is page 1; AJAX fragments begin after that.
- **retry_attempts** (<code>[int](#int)</code>) – 
Attempts for transient 403/429/503 responses.
- **retry_backoff_seconds** (<code>[float](#float)</code>) – 
Base sleep between retry attempts. Delay scales by attempt count.
- **verbose** (<code>[bool](#bool)</code>) – 
Print progress.

**Returns:**

- <code>[IncomingEngagementReport](#lboxdlib.workflows.incoming_engagement.IncomingEngagementReport)</code> – IncomingEngagementReport

#### `lboxdlib.workflows.incoming_engagement_report`

```python
incoming_engagement_report(session, *, pages_stop=-1, following_pages_stop=-1, start_page=1, retry_attempts=3, retry_backoff_seconds=2.0, verbose=False)
```

Count incoming activity appearances for users the signed-in user follows.

**Parameters:**

- **session** (<code>[Any](#typing.Any)</code>) – 
Signed-in curl_cffi / requests-like Letterboxd session.
- **pages_stop** (<code>[int](#int)</code>) – 
Number of incoming activity pages/fragments to scan. ``-1`` means
continue until there are no more incoming activity rows.
- **following_pages_stop** (<code>[int](#int)</code>) – 
Number of following pages to fetch. ``-1`` means all pages.
- **start_page** (<code>[int](#int)</code>) – 
Incoming activity page number to begin counting from. Normally 1.
The first visible page is page 1; AJAX fragments begin after that.
- **retry_attempts** (<code>[int](#int)</code>) – 
Attempts for transient 403/429/503 responses.
- **retry_backoff_seconds** (<code>[float](#float)</code>) – 
Base sleep between retry attempts. Delay scales by attempt count.
- **verbose** (<code>[bool](#bool)</code>) – 
Print progress.

**Returns:**

- <code>[IncomingEngagementReport](#lboxdlib.workflows.incoming_engagement.IncomingEngagementReport)</code> – IncomingEngagementReport

#### `lboxdlib.workflows.like_num_reviews`

```python
like_num_reviews(session, *, count, url=DEFAULT_ACTIVITY_URL, start_page=1, stop_page=None, verbose=False, dry_run=False, interval=0.0, min_rating=None, max_rating=None, retry_attempts=3, retry_backoff_seconds=2.0)
```

Create ``count`` new review likes, or stop when the source is exhausted.

#### `lboxdlib.workflows.like_page_range_reviews`

```python
like_page_range_reviews(session, *, url, start_page, stop_page, like_count=None, verbose=False, dry_run=False, interval=0.0, min_rating=None, max_rating=None, retry_attempts=3, retry_backoff_seconds=2.0)
```

Like eligible reviews from an inclusive page range.

#### `lboxdlib.workflows.like_until_liked_reviews`

```python
like_until_liked_reviews(session, *, url=DEFAULT_ACTIVITY_URL, start_page=1, stop_page=None, consecutive_already_liked=3, like_count=None, verbose=False, dry_run=False, interval=0.0, min_rating=None, max_rating=None, retry_attempts=3, retry_backoff_seconds=2.0)
```

Like reviews until a run of already-liked reviews suggests overlap.

Both activity and review-page candidates have their current review-like state
hydrated before processing.

#### `lboxdlib.workflows.list_diff`

```python
list_diff(list1, list2, key_func=_film_diff_key)
```

Compare two lists of FilmSummary objects and return the differences.

#### `lboxdlib.workflows.reciprocal_follow_cleanup`

Unfollow Letterboxd users who do not follow the signed-in viewer back.

This module compares two standard Letterboxd member-list pages:

    /{viewer}/following/
    /{viewer}/followers/

Fetching/pagination is delegated to the existing project fetch layer. The only
Letterboxd write action is delegated to ``lboxdlib.actions.follows.unfollow_user``.

Typical use:

    from lboxdlib.workflows.reciprocal_follow_cleanup import unfollow_nonfollowers

    result = unfollow_nonfollowers(session, dry_run=True)
    print(result.summary())

    # After reviewing:
    result = unfollow_nonfollowers(session, dry_run=False)

Keep-list entries may be raw slugs, profile URLs/paths, or UserSummary-like
objects with a ``.slug`` attribute.

Follower snapshots may also be raw slugs, profile URLs/paths, or UserSummary-like
objects. When provided, the module uses that supplied follower set instead of
fetching the signed-in viewer's current /followers/ page.

**Classes:**

- [**ReciprocalCleanupResult**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult) – 
- [**ReciprocalUserDecision**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalUserDecision) – Decision made for one user that the viewer follows.

**Functions:**

- [**unfollow_nonfollowers**](#lboxdlib.workflows.reciprocal_follow_cleanup.unfollow_nonfollowers) – Unfollow users the viewer follows who do not follow the viewer back.

**Attributes:**

- [**cleanup_nonreciprocal_following**](#lboxdlib.workflows.reciprocal_follow_cleanup.cleanup_nonreciprocal_following) – 
- [**prune_nonreciprocal_following**](#lboxdlib.workflows.reciprocal_follow_cleanup.prune_nonreciprocal_following) – 
- [**unfollow_nonreciprocal_following**](#lboxdlib.workflows.reciprocal_follow_cleanup.unfollow_nonreciprocal_following) – 

##### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult`

```python
ReciprocalCleanupResult(viewer_slug, following_url, followers_url, following_count, followers_count, keep_count, checked_count, reciprocal_count, keep_list_count, candidate_unfollow_count, unfollowed_count, failed_count, dry_run, follower_source='live', decisions=list())
```

**Functions:**

- [**as_dict**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.as_dict) – 
- [**summary**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.summary) – 

**Attributes:**

- [**candidate_unfollow_count**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.candidate_unfollow_count) (<code>[int](#int)</code>) – 
- [**checked_count**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.checked_count) (<code>[int](#int)</code>) – 
- [**decisions**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.decisions) (<code>[list](#list)[[ReciprocalUserDecision](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalUserDecision)]</code>) – 
- [**dry_run**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.dry_run) (<code>[bool](#bool)</code>) – 
- [**failed_count**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.failed_count) (<code>[int](#int)</code>) – 
- [**follower_source**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.follower_source) (<code>[str](#str)</code>) – 
- [**followers_count**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.followers_count) (<code>[int](#int)</code>) – 
- [**followers_url**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.followers_url) (<code>[str](#str)</code>) – 
- [**following_count**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.following_count) (<code>[int](#int)</code>) – 
- [**following_url**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.following_url) (<code>[str](#str)</code>) – 
- [**keep_count**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.keep_count) (<code>[int](#int)</code>) – 
- [**keep_list_count**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.keep_list_count) (<code>[int](#int)</code>) – 
- [**reciprocal_count**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.reciprocal_count) (<code>[int](#int)</code>) – 
- [**unfollowed_count**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.unfollowed_count) (<code>[int](#int)</code>) – 
- [**viewer_slug**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.viewer_slug) (<code>[str](#str)</code>) – 

###### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.as_dict`

```python
as_dict(*, include_decisions=True)
```

###### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.candidate_unfollow_count`

```python
candidate_unfollow_count: int
```

###### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.checked_count`

```python
checked_count: int
```

###### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.decisions`

```python
decisions: list[ReciprocalUserDecision] = field(default_factory=list)
```

###### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.dry_run`

```python
dry_run: bool
```

###### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.failed_count`

```python
failed_count: int
```

###### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.follower_source`

```python
follower_source: str = 'live'
```

###### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.followers_count`

```python
followers_count: int
```

###### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.followers_url`

```python
followers_url: str
```

###### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.following_count`

```python
following_count: int
```

###### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.following_url`

```python
following_url: str
```

###### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.keep_count`

```python
keep_count: int
```

###### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.keep_list_count`

```python
keep_list_count: int
```

###### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.reciprocal_count`

```python
reciprocal_count: int
```

###### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.summary`

```python
summary()
```

###### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.unfollowed_count`

```python
unfollowed_count: int
```

###### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult.viewer_slug`

```python
viewer_slug: str
```

##### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalUserDecision`

```python
ReciprocalUserDecision(slug, display_name=None, url=None, follows_viewer=False, kept=False, should_unfollow=False, action='keep', reason=None, follow_result=None, error=None)
```

Decision made for one user that the viewer follows.

**Attributes:**

- [**action**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalUserDecision.action) (<code>[str](#str)</code>) – 
- [**display_name**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalUserDecision.display_name) (<code>[str](#str) | None</code>) – 
- [**error**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalUserDecision.error) (<code>[str](#str) | None</code>) – 
- [**follow_result**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalUserDecision.follow_result) (<code>[FollowResult](#lboxdlib.actions.follows.FollowResult) | None</code>) – 
- [**follows_viewer**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalUserDecision.follows_viewer) (<code>[bool](#bool)</code>) – 
- [**kept**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalUserDecision.kept) (<code>[bool](#bool)</code>) – 
- [**reason**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalUserDecision.reason) (<code>[str](#str) | None</code>) – 
- [**should_unfollow**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalUserDecision.should_unfollow) (<code>[bool](#bool)</code>) – 
- [**slug**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalUserDecision.slug) (<code>[str](#str)</code>) – 
- [**url**](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalUserDecision.url) (<code>[str](#str) | None</code>) – 

###### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalUserDecision.action`

```python
action: str = 'keep'
```

###### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalUserDecision.display_name`

```python
display_name: str | None = None
```

###### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalUserDecision.error`

```python
error: str | None = None
```

###### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalUserDecision.follow_result`

```python
follow_result: FollowResult | None = None
```

###### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalUserDecision.follows_viewer`

```python
follows_viewer: bool = False
```

###### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalUserDecision.kept`

```python
kept: bool = False
```

###### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalUserDecision.reason`

```python
reason: str | None = None
```

###### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalUserDecision.should_unfollow`

```python
should_unfollow: bool = False
```

###### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalUserDecision.slug`

```python
slug: str
```

###### `lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalUserDecision.url`

```python
url: str | None = None
```

##### `lboxdlib.workflows.reciprocal_follow_cleanup.cleanup_nonreciprocal_following`

```python
cleanup_nonreciprocal_following = unfollow_nonfollowers
```

##### `lboxdlib.workflows.reciprocal_follow_cleanup.prune_nonreciprocal_following`

```python
prune_nonreciprocal_following = unfollow_nonfollowers
```

##### `lboxdlib.workflows.reciprocal_follow_cleanup.unfollow_nonfollowers`

```python
unfollow_nonfollowers(session, *, keep_list=None, followers_snapshot=None, followers=None, dry_run=True, pages=None, start=1, max_unfollows=-1, verbose=False, retry_attempts=3, retry_backoff_seconds=2.0, timeout=None)
```

Unfollow users the viewer follows who do not follow the viewer back.

**Parameters:**

- **session** (<code>[Any](#typing.Any)</code>) – 
Authenticated Letterboxd session.
- **keep_list** (<code>[Iterable](#typing.Iterable)[[Any](#typing.Any)] | None</code>) – 
Optional users to never unfollow. Each item may be a slug, profile
URL/path, or object with ``.slug``.
- **followers_snapshot** (<code>[Iterable](#typing.Iterable)[[Any](#typing.Any)] | None</code>) – 
Optional snapshot of users who should count as following the viewer.
Each item may be a slug, profile URL/path, or object with ``.slug``.
When provided, the current /followers/ page is not fetched. This is
useful when comparing against a recent saved follower set rather
than the live current followers list.
- **followers** (<code>[Iterable](#typing.Iterable)[[Any](#typing.Any)] | None</code>) – 
Short alias for ``followers_snapshot``. Do not pass both.
- **dry_run** (<code>[bool](#bool)</code>) – 
When True, only reports who would be unfollowed. Set False to
actually call ``unfollow_user``.
- **pages** (<code>[int](#int) | None</code>) – 
Optional page limit for both /following/ and /followers/. ``None``
means fetch all pages according to the standard page handler.
- **start** (<code>[int](#int)</code>) – 
Starting page for both lists. Usually leave as 1.
- **max_unfollows** (<code>[int](#int)</code>) – 
Maximum number of users to unfollow. ``-1`` means no explicit limit.
In dry-run mode, this limits the number of dry-run unfollow
candidates marked as ``dry_run_unfollow``.
- **verbose** (<code>[bool](#bool)</code>) – 
Print progress.
- **retry_attempts** (<code>[int](#int)</code>) – 
Retry attempts passed through to ``unfollow_user`` for write actions.
- **retry_backoff_seconds** (<code>[float](#float)</code>) – 
Retry backoff passed through to ``unfollow_user`` for write actions.
- **timeout** (<code>[float](#float) | None</code>) – 
Request timeout passed through to ``unfollow_user`` for write actions.

**Returns:**

- <code>[ReciprocalCleanupResult](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult)</code> – ReciprocalCleanupResult with a per-user decision log.

##### `lboxdlib.workflows.reciprocal_follow_cleanup.unfollow_nonreciprocal_following`

```python
unfollow_nonreciprocal_following = unfollow_nonfollowers
```

#### `lboxdlib.workflows.scrape_films`

Command-line tool to scrape FilmSummary records from a Letterboxd page.

<details class="supports" open markdown="1">
<summary>Supports</summary>

- standard paginated pages
- cursor/infinite-scroll pages
- comparing two sources with --diff

</details>

Non-enriched mode returns incomplete FilmSummary records parsed from LazyPoster
DOM nodes. Enriched mode fetches only film lids, then hydrates them into full
FilmSummary records via FilmHydrator and the configured generator list.

Optional OMDb enrichment can add full OMDb plots to hydrated FilmSummary records
when --omdb-plot is used.

**Functions:**

- [**compare_two_lists**](#lboxdlib.workflows.scrape_films.compare_two_lists) – Fetch all films from two Letterboxd URLs and compare them.
- [**enrich_films_with_omdb_plots**](#lboxdlib.workflows.scrape_films.enrich_films_with_omdb_plots) – Add full OMDb plots to FilmSummary records in place.
- [**fetch_all_films**](#lboxdlib.workflows.scrape_films.fetch_all_films) – Fetch FilmSummary records from a Letterboxd URL.
- [**list_diff**](#lboxdlib.workflows.scrape_films.list_diff) – Compare two lists of FilmSummary objects and return the differences.
- [**main**](#lboxdlib.workflows.scrape_films.main) – 
- [**resolve_omdb_api_key**](#lboxdlib.workflows.scrape_films.resolve_omdb_api_key) – Resolve OMDb API key from CLI arg or OMDB_API_KEY environment variable.

**Attributes:**

- [**FIELD_ALIASES**](#lboxdlib.workflows.scrape_films.FIELD_ALIASES) – 

##### `lboxdlib.workflows.scrape_films.FIELD_ALIASES`

```python
FIELD_ALIASES = {}
```

##### `lboxdlib.workflows.scrape_films.compare_two_lists`

```python
compare_two_lists(session, url1, url2, user=None, enrich=False, *, max_pages=None, timeout=30, verbose=True, generator_list_slug='generator', cleanup=True, omdb_plot=False, omdb_api_key=None, omdb_cache=Path('omdb_plot_cache.json'))
```

Fetch all films from two Letterboxd URLs and compare them.

##### `lboxdlib.workflows.scrape_films.enrich_films_with_omdb_plots`

```python
enrich_films_with_omdb_plots(films, *, api_key, cache_path=None, verbose=True)
```

Add full OMDb plots to FilmSummary records in place.

This requires hydrated FilmSummary records with imdb_id available through
their links.

##### `lboxdlib.workflows.scrape_films.fetch_all_films`

```python
fetch_all_films(session, url, user=None, enrich=False, *, max_pages=None, timeout=30, verbose=True, generator_list_slug='generator', cleanup=True, omdb_plot=False, omdb_api_key=None, omdb_cache=Path('omdb_plot_cache.json'))
```

Fetch FilmSummary records from a Letterboxd URL.

<details class="if-enrich-is-false" open markdown="1">
<summary>If enrich is False</summary>

Returns incomplete FilmSummary records parsed from LazyPoster DOM nodes.

</details>

<details class="if-enrich-is-true" open markdown="1">
<summary>If enrich is True</summary>

Fetches bare film lids from the listing page, then hydrates them through
FilmHydrator/ListManager using the generator list.

</details>

<details class="if-omdb_plot-is-true" open markdown="1">
<summary>If omdb_plot is True</summary>

Adds full OMDb plots to hydrated FilmSummary records using imdb_id.

</details>

timeout is retained for CLI/API compatibility, but page_handling currently
does not accept timeout.

##### `lboxdlib.workflows.scrape_films.list_diff`

```python
list_diff(list1, list2, key_func=_film_diff_key)
```

Compare two lists of FilmSummary objects and return the differences.

##### `lboxdlib.workflows.scrape_films.main`

```python
main()
```

##### `lboxdlib.workflows.scrape_films.resolve_omdb_api_key`

```python
resolve_omdb_api_key(args, parser)
```

Resolve OMDb API key from CLI arg or OMDB_API_KEY environment variable.

#### `lboxdlib.workflows.unfollow_nonfollowers`

```python
unfollow_nonfollowers(session, *, keep_list=None, followers_snapshot=None, followers=None, dry_run=True, pages=None, start=1, max_unfollows=-1, verbose=False, retry_attempts=3, retry_backoff_seconds=2.0, timeout=None)
```

Unfollow users the viewer follows who do not follow the viewer back.

**Parameters:**

- **session** (<code>[Any](#typing.Any)</code>) – 
Authenticated Letterboxd session.
- **keep_list** (<code>[Iterable](#typing.Iterable)[[Any](#typing.Any)] | None</code>) – 
Optional users to never unfollow. Each item may be a slug, profile
URL/path, or object with ``.slug``.
- **followers_snapshot** (<code>[Iterable](#typing.Iterable)[[Any](#typing.Any)] | None</code>) – 
Optional snapshot of users who should count as following the viewer.
Each item may be a slug, profile URL/path, or object with ``.slug``.
When provided, the current /followers/ page is not fetched. This is
useful when comparing against a recent saved follower set rather
than the live current followers list.
- **followers** (<code>[Iterable](#typing.Iterable)[[Any](#typing.Any)] | None</code>) – 
Short alias for ``followers_snapshot``. Do not pass both.
- **dry_run** (<code>[bool](#bool)</code>) – 
When True, only reports who would be unfollowed. Set False to
actually call ``unfollow_user``.
- **pages** (<code>[int](#int) | None</code>) – 
Optional page limit for both /following/ and /followers/. ``None``
means fetch all pages according to the standard page handler.
- **start** (<code>[int](#int)</code>) – 
Starting page for both lists. Usually leave as 1.
- **max_unfollows** (<code>[int](#int)</code>) – 
Maximum number of users to unfollow. ``-1`` means no explicit limit.
In dry-run mode, this limits the number of dry-run unfollow
candidates marked as ``dry_run_unfollow``.
- **verbose** (<code>[bool](#bool)</code>) – 
Print progress.
- **retry_attempts** (<code>[int](#int)</code>) – 
Retry attempts passed through to ``unfollow_user`` for write actions.
- **retry_backoff_seconds** (<code>[float](#float)</code>) – 
Retry backoff passed through to ``unfollow_user`` for write actions.
- **timeout** (<code>[float](#float) | None</code>) – 
Request timeout passed through to ``unfollow_user`` for write actions.

**Returns:**

- <code>[ReciprocalCleanupResult](#lboxdlib.workflows.reciprocal_follow_cleanup.ReciprocalCleanupResult)</code> – ReciprocalCleanupResult with a per-user decision log.

