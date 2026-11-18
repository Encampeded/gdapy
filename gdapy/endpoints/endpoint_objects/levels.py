from base64 import urlsafe_b64decode
from typing import ClassVar
from zlib import decompress

from attrs import define, field
from cattrs.gen import make_dict_unstructure_fn

from ...enums import DemonDifficulty, Difficulty, LevelLength, OfficialSong
from ..gd_objects import (
    DeathMarker,
    DownloadLevel,
    GlobalProgress,
    LevelSong,
    SearchLevel,
    TinyUser,
    gd_converter,
)
from .page import PageInfo


@define
class GetDeathDataResponse:
    unknown1: int
    unknown2: int
    death_markers: list[DeathMarker]
    global_progress: GlobalProgress

    @classmethod
    def from_string(cls, raw_data: str):
        raw_death_data: list = raw_data.split(";")
        raw_death_data[2] = (
            decompress(urlsafe_b64decode(raw_death_data[2].encode()), 15 | 32)
            .decode()
            .split("|")
        )

        death_markers: list[DeathMarker] = [
            DeathMarker.from_array_string(raw_death_marker)
            for raw_death_marker in raw_death_data[2][0].split(";")
        ]

        global_progress: GlobalProgress = GlobalProgress(raw_death_data[2][1])

        return cls(
            unknown1=int(raw_death_data[0]),
            unknown2=int(raw_death_data[1]),
            death_markers=death_markers,
            global_progress=global_progress,
        )


@define
class DownloadLevelResponse:
    """Represents a response from downloadGJLevel22.php

    Attributes:
        level (DownloadLevel): The downloaded level
        user (TinyUser | None):
            The user who uploaded the level. Only returned by daily,
            weekly, or event level downloads
        songs (list[Song]): A list of songs the level uses
        extra_artist_names (list[tuple[int, str]]):
            A list of extra artists' names from songs, deduplicated,
            in the format (artist_id, artist_name)
        extra_data (str):
            Presently undocumented data returned at the end of the response
    """

    level: DownloadLevel
    user: TinyUser | None
    songs: list[LevelSong]
    extra_artist_names: list[tuple[int, str]]
    death_data: GetDeathDataResponse
    extra_data: str


@define
class GetLevelsResponse:
    """Represents a response from getGJLevels21.php

    Attributes:
        levels (list[SearchLevel])
        creators (list[TinyUser])
        songs (list[LevelSong])
        page_info (PageInfo)
    """

    levels: list[SearchLevel]
    creators: list[TinyUser]
    songs: list[LevelSong]
    page_info: PageInfo


@define
class SearchFilters:
    ALIASES: ClassVar[dict[str, str]] = {
        "difficulties": "diff",
        "demon_difficulty": "demonFilter",
        "lengths": "len",
        "is_rated": "star",
        "only_uncompleted": "uncompleted",
        "only_completed": "onlycompleted",
        "completed_levels": "completedLevels",
        "is_original": "original",
        "has_coins": "coins",
        "is_two_player": "twoPlayer",
        "song_id": "song",
        "uses_custom_song": "customSong",
        "is_unrated": "noStar",
        "is_featured": "featured",
        "is_epic": "epic",
        "is_legendary": "mythic",
        "is_mythic": "legendary",
    }

    difficulties: list[Difficulty] = field(factory=list)
    demon_difficulty: DemonDifficulty | None = None

    lengths: list[LevelLength] = field(factory=list)
    is_rated: bool = False

    # Following are in the "Advanced Options" menu in the client

    only_uncompleted: bool = False
    only_completed: bool = False
    completed_levels: list[int] = field(factory=list)
    # completed_levels is a comma seperated list of your completed levels for the above filters
    # I wonder if we could auto generate them if logged in...

    is_original: bool = False
    has_coins: bool = False
    is_two_player: bool = False

    song_id: OfficialSong | int | None = None
    uses_custom_song: bool = False

    # is_rated isn't for only star_rated levels; that filter just doesn't exist lmao
    is_unrated: bool = False
    is_featured: bool = False
    is_epic: bool = False
    is_legendary: bool = False
    is_mythic: bool = False

    validate_filters: bool = True

    def to_dict(self):
        if self.validate_filters:
            self.validate()

        return {
            self.ALIASES[key]: value
            for key, value in gd_converter.unstructure(self).items()
        }

    def validate(self):

        exclusive_difficulties = [d for d in self.difficulties if d < 0]

        if not len(exclusive_difficulties) < 2:
            raise ValueError(
                "Difficulties contain more than one exclusive value (N/A, Demon, and Auto)"
            )

        if self.uses_custom_song and isinstance(self.song_id, OfficialSong):
            raise ValueError(
                "SongID is an OfficialSong when searching for custom songs!"
            )

        if self.demon_difficulty and not self.difficulties:
            self.difficulties.append(Difficulty.DEMON)


gd_converter.register_unstructure_hook(
    SearchFilters,
    make_dict_unstructure_fn(SearchFilters, gd_converter, _cattrs_omit_if_default=True),
)
