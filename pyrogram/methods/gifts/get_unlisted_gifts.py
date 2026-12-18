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
from typing import List

import pyrogram
from pyrogram import raw, types


class GetUnlistedGifts:
    async def get_unlisted_gifts(
        self: "pyrogram.Client",
        gift_ids: List[int],
        offset: str = "",
        limit: int = 50,
        offerable: bool = None,
        number: int = None,
        model_ids: List[int] = None,
        pattern_ids: List[int] = None,
        backdrop_ids: List[int] = None
    ) -> "types.ResaleGifts":
        """Get collectible gifts that are not on sale.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            gift_ids (List of ``int``):
                Identifiers of the base gifts to list.

            offset (``str``, *optional*):
                ``next_offset`` of the previous result, to get the next page.

            limit (``int``, *optional*):
                Maximum number of gifts to return.

            offerable (``bool``, *optional*):
                Only gifts whose owners accept offers.

            number (``int``, *optional*):
                Only the gift with this collectible number.

            model_ids (List of ``int``, *optional*):
                Only gifts with one of these models (document identifiers).

            pattern_ids (List of ``int``, *optional*):
                Only gifts with one of these patterns (document identifiers).

            backdrop_ids (List of ``int``, *optional*):
                Only gifts with one of these backdrops.

        Returns:
            :obj:`~pyrogram.types.ResaleGifts`: The gifts with ``count`` and ``next_offset``.

        Example:
            .. code-block:: python

                r = await app.get_unlisted_gifts([gift_id], offerable=True)
                for gift in r.gifts:
                    print(gift.title, gift.num)
        """
        attributes = (
            [raw.types.StarGiftAttributeIdModel(document_id=i) for i in model_ids or []]
            + [raw.types.StarGiftAttributeIdPattern(document_id=i) for i in pattern_ids or []]
            + [raw.types.StarGiftAttributeIdBackdrop(backdrop_id=i) for i in backdrop_ids or []]
        )

        r = await self.invoke(
            raw.functions.payments.GetUnlistedStarGifts(
                gift_ids=gift_ids,
                offset=offset,
                limit=limit,
                offerable=offerable,
                gift_num=number,
                attributes=attributes or None
            )
        )

        return types.ResaleGifts._parse(self, r)
