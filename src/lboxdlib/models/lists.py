"""Read-only list records; independent of the account list-command payloads."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any, Generic, TypeVar
from urllib.parse import urljoin, urlsplit

from lboxdlib.models.typedefs import FilmSummary

T = TypeVar("T")


@dataclass
class SearchPage(Generic[T]):
    items: list[T] = field(default_factory=list)
    next_cursor: str | None = None
    next_url: str | None = None
    pages_fetched: int = 0

    @property
    def has_more(self) -> bool:
        return bool(self.next_cursor or self.next_url)

    def to_dict(self) -> dict[str, Any]:
        return {
            "items": [
                item.to_dict() if hasattr(item, "to_dict") else asdict(item) for item in self.items
            ],
            "next_cursor": self.next_cursor,
            "next_url": self.next_url,
            "has_more": self.has_more,
            "pages_fetched": self.pages_fetched,
        }


@dataclass
class ListSummary:
    url: str
    name: str
    owner: str | None = None
    film_count: int | None = None
    list_id: str | None = None
    description: str | None = None
    description_html: str | None = None
    boxd_it_code: str | None = field(default=None, kw_only=True)

    @classmethod
    def from_manager_record(cls, record: dict[str, Any], *, owner: str) -> ListSummary:
        """Adapt an /s/load-lists record without treating it as a scraped card.

        Current records expose link, numEntries and boxdItCode. Older library
        consumers may have url, filmCount and slug instead. Reject missing
        identities rather than silently dropping the user's personal lists.
        """
        link = record.get("link") or record.get("url")
        if not link and record.get("slug"):
            link = f"/{owner}/list/{record['slug']}/"
        if not isinstance(link, str) or not link:
            raise ValueError("Personal list record is missing link/url")
        url = urljoin("https://letterboxd.com", link)
        if urlsplit(url).hostname not in {"letterboxd.com", "www.letterboxd.com"}:
            raise ValueError("Personal list record contains an invalid Letterboxd link")
        count = record.get("numEntries", record.get("filmCount"))
        return cls(
            url=url,
            name=record.get("name") or record.get("slug") or "Untitled list",
            owner=owner,
            film_count=int(count) if count is not None else None,
            list_id=str(record["id"]) if record.get("id") is not None else None,
            description=record.get("description"),
            description_html=record.get("descriptionHtml"),
            boxd_it_code=record.get("boxdItCode"),
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class ListEntry:
    position: int  # zero-based source position, including across pages
    film: FilmSummary
    notes: str | None = None
    notes_html: str | None = None
    entry_id: str | None = None
    # False when the source page omits notes, so notes=None means unknown, not absent.
    notes_available: bool = True

    def to_dict(self) -> dict[str, Any]:
        return {**asdict(self), "film": self.film.to_dict()}


@dataclass
class ListDetails(ListSummary):
    ranked: bool | None = None
    entries: list[ListEntry] = field(default_factory=list)
    next_url: str | None = None
    pages_fetched: int = 0

    @property
    def complete(self) -> bool:
        return self.next_url is None

    @property
    def notes_available(self) -> bool:
        """False when any loaded entry came from a page that does not show notes."""
        return all(entry.notes_available for entry in self.entries)

    def to_dict(self) -> dict[str, Any]:
        return {
            **asdict(self),
            "entries": [e.to_dict() for e in self.entries],
            "complete": self.complete,
            "notes_available": self.notes_available,
        }
