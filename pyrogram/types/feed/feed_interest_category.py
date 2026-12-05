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

from pyrogram import raw, types
from ..object import Object


class FeedInterestCategory(Object):
    """An interest category of the feed.

    Parameters:
        id (``int``):
            Unique identifier of the category.

        title (``str``):
            Title of the category.

        emoji (``str``, *optional*):
            Emoji of the category.

        emoji_document_id (``int``, *optional*):
            Identifier of the custom emoji of the category.

        is_selected (``bool``):
            The category is chosen by the user.
    """

    def __init__(
        self, *,
        id: int,
        title: str,
        emoji: Optional[str] = None,
        emoji_document_id: Optional[int] = None,
        is_selected: bool = False
    ):
        super().__init__()

        self.id = id
        self.title = title
        self.emoji = emoji
        self.emoji_document_id = emoji_document_id
        self.is_selected = is_selected

    @staticmethod
    def _parse(categories: raw.types.feed.InterestCategories) -> List["FeedInterestCategory"]:
        return types.List(
            FeedInterestCategory(
                id=c.id,
                title=c.title,
                emoji=c.emoji,
                emoji_document_id=c.emoji_document_id,
                is_selected=c.id in categories.selected
            )
            for c in categories.categories
        )
