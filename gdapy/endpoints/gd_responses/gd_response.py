from abc import ABC, abstractmethod
from typing import Self


class GDResponse(ABC):

    @classmethod
    @abstractmethod
    def from_string(cls, raw_response: str) -> Self:
        pass
