from typing import ClassVar

from attrs import define

from ...enums import PlatformID
from .gd_object import GDArrayObject, GDObject
from .gd_types import QuotedLink


class Song(GDObject):
    object_type: ClassVar[str] = "Song"
    delimiter: ClassVar[str] = "~|~"

    @classmethod
    def _clean(cls, raw_dict: dict) -> dict:
        if raw_dict.get("extraArtistIDs", False):
            raw_dict["extraArtistIDs"] = raw_dict["extraArtistIDs"].replace(".", ",")

        return super()._clean(raw_dict)


@define
class ArtistLink(GDArrayObject):
    artist_id: int
    platform_id: PlatformID
    unk: str
    url: QuotedLink


#     @classmethod
#     def from_string(cls, raw_string: str) -> Self:
#         parts: list[str] = raw_string.split(",")
#
#         return cls(
#             int(raw_string[0]),
#             PlatformID(int(raw_string[1])),
#             parts[2],
#             unquote(parts[3]),
#         )


@define
class TopArtist(Song):
    ## BEGIN AUTO GENERATED FIELDS
    artist_id: int
    artist_name: str
    youtube_url: str | None = None
    artist_links: str | None = None
    ## END AUTO GENERATED FIELDS


@define
class LevelSong(Song):
    ## BEGIN AUTO GENERATED FIELDS
    id: int
    name: str
    artist_id: int
    artist_name: str
    size: float
    video_id: str
    youtube_url: str
    is_verified: bool
    link: QuotedLink
    download_soundtrack_override: str
    nong_enum: int | None = None
    extra_artist_ids: list[int] | None = None
    new: bool | None = None
    new_type: int | None = None
    artist_links: str | None = None
    ## END AUTO GENERATED FIELDS


@define
class DownloadSong(Song):
    ## BEGIN AUTO GENERATED FIELDS
    id: int
    name: str
    artist_id: int
    artist_name: str
    size: float
    video_id: str
    youtube_url: str
    is_verified: bool
    link: QuotedLink
    download_soundtrack_override: str
    nong_enum: int | None = None
    extra_artist_ids: list[int] | None = None
    new: bool | None = None
    song_link: str | None = None
    artist_links: str | None = None
    ## END AUTO GENERATED FIELDS
