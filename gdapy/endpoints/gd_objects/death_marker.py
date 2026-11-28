from typing import Annotated, Self

from attrs import define, field
from cattrs import override

from .gd_object import GDArrayObject


@define
class DeathMarker(GDArrayObject):
    x: int
    y: int
    deaths: int
    death_percentage: Annotated[
        float, override(struct_hook=lambda p, _: float(p) / 10)
    ]
    wall_percentage: Annotated[
        float, override(struct_hook=lambda p, _: float(p) / 10)
    ]
    unknown: int
    stars: int
    death_percentage_border: int
    wall_percentage_border: int

    def old_from_string(self, raw_death_marker):
        death_marker = [int(i) for i in raw_death_marker.split(",")]

        self.x = death_marker[0]
        self.y = death_marker[1]
        self.deaths = death_marker[2]
        self.death_percentage = death_marker[3] / 10
        self.wall_percentage = death_marker[4] / 10
        self.unknown = death_marker[5]
        self.stars = death_marker[6]
        self.death_percentage_border = death_marker[7]
        self.wall_percentage_border = death_marker[8]


@define
class GlobalProgress:
    """The global progress on a level

    Attributes:
        attempts (int): The total number of global attempts
        completions (int): The total number of global completions

    Examples:
        >>> progress = GlobalProgress(raw_global_progress)
        >>> progress[30]
        30

    """

    attempts: int
    completions: int
    _progress: tuple[int, ...] = field(repr=False)

    @classmethod
    def from_string(cls, raw_response: str) -> Self:
        global_progress = [int(i) for i in raw_response.split(",")]

        attempts = global_progress[101]
        completions = global_progress[102]
        progress = tuple(global_progress[:101])

        return cls(
            attempts=attempts,
            completions=completions,
            progress=progress
        )


    def __getitem__(self, index: int) -> int:
        if not (0 <= index <= 100):
            raise ValueError()

        return self._progress[index]
