#  Pyrogram - Telegram MTProto API Client Library for Python
#  Copyright (C) 2017-present Dan <https://github.com/delivrance>
#
#  This file is part of Pyrogram.
#
#  Pyrogram is free software: you can redistribute it and/or modify
#  it under the terms of the GNU Lesser General Public License as published
#  by the Free Software Foundation, either version 3 of the License, or
#  (at your option) any later version.
#
#  Pyrogram is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#  GNU Lesser General Public License for more details.
#
#  You should have received a copy of the GNU Lesser General Public License
#  along with Pyrogram.  If not, see <http://www.gnu.org/licenses/>.

from typing import List, Optional

import pyrogram
from pyrogram import raw, types
from ..object import Object


class ResaleGifts(Object):
    """A page of collectible gifts on sale, or of collectible gifts not on sale.

    Parameters:
        count (``int``):
            Total number of gifts on sale.

        gifts (List of :obj:`~pyrogram.types.StarGiftUnique`):
            The gifts of this page.

        next_offset (``str``, *optional*):
            Pass it as ``offset`` to get the next page. None if this is the last one.

        unlisted_count (``int``, *optional*):
            Number of gifts of the same type that are not on sale.
    """

    def __init__(
        self, *,
        count: int,
        gifts: List["types.StarGiftUnique"],
        next_offset: Optional[str] = None,
        unlisted_count: Optional[int] = None
    ):
        super().__init__()

        self.count = count
        self.gifts = gifts
        self.next_offset = next_offset
        self.unlisted_count = unlisted_count

    @staticmethod
    def _parse(client: "pyrogram.Client", result) -> "ResaleGifts":
        return ResaleGifts(
            count=result.count,
            gifts=types.List(
                types.StarGiftUnique._parse(client, g)
                for g in result.gifts
                if isinstance(g, raw.types.StarGiftUnique)
            ),
            next_offset=result.next_offset,
            unlisted_count=getattr(result, "unlisted_count", None)
        )
