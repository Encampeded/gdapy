from base64 import urlsafe_b64decode
from itertools import batched
from typing import Self
from zlib import decompress

from attrs import define, field

from gdapy.endpoints.gd_responses.gd_response import GDResponse

from ..gd_objects import BeatenLevel, BeatenMapPack


@define
class SyncAccountResponse(GDResponse):
    """syncGJAccountNew.php response

    Attributes:
        save_CCGameManager (str)
        save_CCLocalLevels (str)
        game_version (int): The game_version sent when saving
        binary_version (int): The binary_version sent when saving
        levels (list[BeatenLevel]): A list of the user's beaten rated levels
        map_packs (list[BeatenMapPack]): A list of the user's beaten map packs
    """

    save_CCGameManager: str
    save_CCLocalLevels: str

    game_version: int
    binary_version: int
    levels: list[BeatenLevel]
    map_packs: list[BeatenMapPack]

    @classmethod
    def from_string(cls, raw_response: str) -> Self:
        raw_data = raw_response.split(";")

        # TODO: Decompress these for the user?
        save_CCGameManager = raw_data[0]
        save_CCLocalLevels = raw_data[1]

        game_version = int(raw_data[2])
        binary_version = int(raw_data[3])

        def decode(raw_data: str) -> str:
            return decompress(urlsafe_b64decode(raw_data[20:-20].encode())).decode()

        raw_levels = decode(raw_data[4])
        raw_map_packs = decode(raw_data[5])

        levels: list[BeatenLevel] = [
            BeatenLevel(int(level_id), int(stars))
            for level_id, stars in batched(raw_levels.split(","), 2)
        ]

        map_packs: list[BeatenMapPack] = [
            BeatenMapPack.from_string(raw_map_pack)
            for raw_map_pack in raw_map_packs.split("|")
        ]

        return cls(
            save_CCGameManager=save_CCGameManager,
            save_CCLocalLevels=save_CCLocalLevels,
            game_version=game_version,
            binary_version=binary_version,
            levels=levels,
            map_packs=map_packs,
        )

    def __repr__(self):
        repr = "SyncAccountResponse("

        def truncate_str(string: str, maxlen: int = 64) -> str:
            return string[:maxlen] + "..." if len(string) > maxlen else string

        # FIXME: atp i should just write some nice repr helpers for objects that need them
        repr += "save_CCGameManager='" + truncate_str(self.save_CCGameManager) + "', "
        repr += "save_CCLocalLevels=" + truncate_str(self.save_CCLocalLevels) + "', "
        repr += "game_version=" + str(self.game_version) + ", "
        repr += "binary_version=" + str(self.binary_version) + ", "
        repr += "levels=" + self.levels[:16].__repr__() + ", "
        repr += "map_packs=" + self.map_packs[:16].__repr__() + ", "

        return repr


@define
class AccountSettings:
    """A user's account settings.

    Attributes:
        message (int, optional): Who the user allows messages from: 0: Anyone, 1: Friends, 2: No one.
        friend_request (int, optional): Who the user allows friend requests from: 0: Anyone, 1: No one.
        comment (int, optional): Who the user allows to view their comments: 0: Anyone, 1: Friends, 2: No one.
        youtube (str, optional): The user's YouTube channel ID (after youtube.com/channel/)
        twitter (str, optional): The user's Twitter handle.
        twitch (str, optional): The user's Twitch username.
        instagram (str, optional): The user's Instagram username.
        tiktok (str, optional): The user's TikTok handle.
        discord (str, optional): The user's Discord handle.
        custom (str, optional): The user's custom one-time authentication token.
    """

    messages: int | None = field(default=None, alias="mS")
    friend_requests: int | None = field(default=None, alias="frS")
    comments: int | None = field(default=None, alias="cS")

    youtube: str | None = field(default=None, alias="yt")
    twitter: str | None = None
    twitch: str | None = None
    instagram: str | None = None
    tiktok: str | None = None
    discord: str | None = None

    custom: str | None = None
