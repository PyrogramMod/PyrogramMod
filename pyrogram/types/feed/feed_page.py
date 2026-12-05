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
from pyrogram import raw, types, utils
from ..object import Object


class FeedPage(Object):
    """A page of posts of the news feed.

    Parameters:
        messages (List of :obj:`~pyrogram.types.Message`):
            The posts.

        max_position (:obj:`~pyrogram.types.FeedPosition`, *optional*):
            Position of the newest post of the page.

        min_position (:obj:`~pyrogram.types.FeedPosition`, *optional*):
            Position of the oldest post of the page. Use it as ``offset_position`` to get the next page.

        read_max_position (:obj:`~pyrogram.types.FeedPosition`, *optional*):
            Position up to which the feed was read.

        settings (:obj:`~pyrogram.types.FeedSettings`):
            Settings of the feed.
    """

    def __init__(
        self, *,
        messages: List["types.Message"],
        max_position: Optional["types.FeedPosition"] = None,
        min_position: Optional["types.FeedPosition"] = None,
        read_max_position: Optional["types.FeedPosition"] = None,
        settings: "types.FeedSettings"
    ):
        super().__init__()

        self.messages = messages
        self.max_position = max_position
        self.min_position = min_position
        self.read_max_position = read_max_position
        self.settings = settings

    @staticmethod
    async def _parse(client: "pyrogram.Client", feed: raw.types.feed.FeedMessages) -> "FeedPage":
        position = lambda p: types.FeedPosition._parse(p) if p else None

        return FeedPage(
            messages=await utils.parse_messages(client, feed),
            max_position=position(feed.max_position),
            min_position=position(feed.min_position),
            read_max_position=position(feed.read_max_position),
            settings=types.FeedSettings._parse(feed.settings)
        )
