from typing import Self

from attrs import define

from ..gd_objects.gd_object import GDObject


class PageInfo:
    def __init__(self, raw_page: str):
        raw_data = [int(val) for val in raw_page.split(":")]

        self.total = raw_data[0]
        self.offset = raw_data[1]
        self.page_size = raw_data[2]

    def __repr__(self):
        return f"PageInfo({self.offset + 1} to {self.offset + self.page_size} of {self.total})"


@define
class Page[T]:
    content: list[T]
    page_info: PageInfo

    @classmethod
    def from_string(cls, raw_response: str, content_type: type[GDObject]) -> Self:
        raw_content, _, raw_page_info = raw_response.partition("#")

        comments = [
            content_type.from_string(comment)
            for comment in raw_content.split("|")
        ]

        page_info = PageInfo(raw_page_info)

        return cls(comments, page_info)
