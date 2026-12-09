from __future__ import annotations

from copy import copy
from typing import Any, Self, cast

from dfont.error import DFontParseError
from dfont.resources.resource import Resource
from dfont.utils.stream import Stream

_TAG = 'sfnt'


class SfntResource(Resource):
    """An 'sfnt' resource holding an entire SFNT font as opaque bytes.

    This wrapper preserves the font bytes without parsing the SFNT table directory
    or individual font tables.

    Attributes:
        data:
            Complete embedded SFNT font, excluding the resource-length word.
    """

    @classmethod
    def parse(
            cls,
            stream: Stream,
            data_length: int,
            tag: str,
            id: int,
            name: str | None,
            attributes: int = 0,
    ) -> Self:
        if tag != _TAG:
            raise DFontParseError(f'expected resource tag {_TAG!r}, got {tag!r}')

        data = stream.read(data_length)
        return cls(id, data, name, attributes)

    data: bytes

    def __init__(
            self,
            id: int,
            data: bytes,
            name: str | None = None,
            attributes: int = 0,
    ) -> None:
        super().__init__(id, name, attributes)
        self.data = data

    def __copy__(self) -> Self:
        return cast(type[Self], type(self))(
            self.id,
            self.data,
            self.name,
            self.attributes,
        )

    def __deepcopy__(self, memo: dict[int, Any]) -> Self:
        return copy(self)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, SfntResource):
            return NotImplemented
        return (super().__eq__(other) and
                self.data == other.data)

    @property
    def tag(self) -> str:
        return _TAG

    def dump(self, stream: Stream) -> int:
        return stream.write(self.data)
