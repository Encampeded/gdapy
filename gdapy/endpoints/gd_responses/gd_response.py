from abc import ABC, abstractmethod
from typing import Self


class GDResponse(ABC):

    @abstractmethod
    @classmethod
    def from_string(cls, raw_response: str) -> Self:
        pass
