from __future__ import annotations

from abc import ABC, abstractmethod
from copy import copy, deepcopy
from typing import Any, Self

from dfont.utils.stream import Stream


class Resource(ABC):
    """Base class for one tagged resource and its resource-map metadata.

    Resource payload codecs receive a Stream at the beginning of the payload;
    the enclosing four-byte payload length is handled by DFont.

    Attributes:
        id:
            Signed 16-bit resource ID; the pair (tag, id) identifies a resource in a file.
        name:
            Optional resource name, encoded as a Mac Roman Pascal string in the name list.
        attributes:
            Unsigned 8-bit resource attributes from the reference entry.
    """

    @classmethod
    @abstractmethod
    def parse(
            cls,
            stream: Stream,
            data_length: int,
            tag: str,
            id: int,
            name: str | None,
            attributes: int = 0,
    ) -> Self:
        raise NotImplementedError()

    id: int
    name: str | None
    attributes: int

    def __init__(
            self,
            id: int,
            name: str | None = None,
            attributes: int = 0,
    ) -> None:
        self.id = id
        self.name = name
        self.attributes = attributes

    @abstractmethod
    def __copy__(self) -> Self:
        raise NotImplementedError()

    @abstractmethod
    def __deepcopy__(self, memo: dict[int, Any]) -> Self:
        raise NotImplementedError()

    @abstractmethod
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Resource) or type(self) is not type(other):
            return NotImplemented
        return (self.id == other.id and
                self.name == other.name and
                self.attributes == other.attributes)

    @property
    @abstractmethod
    def tag(self) -> str:
        raise NotImplementedError()

    @abstractmethod
    def dump(self, stream: Stream) -> int:
        raise NotImplementedError()

    def copy(self) -> Self:
        return copy(self)

    def deepcopy(self) -> Self:
        return deepcopy(self)
