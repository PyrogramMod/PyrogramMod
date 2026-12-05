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


class ForYouFeed(Object):
    """The recommended "For You" feed.

    Parameters:
        messages (List of :obj:`~pyrogram.types.Message`):
            The recommended posts, in order. Posts shown together as a group are consecutive.

        has_interest_categories (``bool``):
            The feed asks the user to choose interest categories.
            See :meth:`~pyrogram.Client.get_feed_interest_categories`.

        recommendation_id (``int``, *optional*):
            Identifier of the recommendation, useful to report feed events.
    """

    def __init__(
        self, *,
        messages: List["types.Message"],
        has_interest_categories: bool,
        recommendation_id: Optional[int] = None
    ):
        super().__init__()

        self.messages = messages
        self.has_interest_categories = has_interest_categories
        self.recommendation_id = recommendation_id

    @staticmethod
    async def _parse(client: "pyrogram.Client", feed: raw.types.feed.ForYouFeed) -> "ForYouFeed":
        users = {i.id: i for i in feed.users}
        chats = {i.id: i for i in feed.chats}
        messages = types.List()
        has_interest_categories = False

        for item in feed.items:
            if isinstance(item, raw.types.FeedItemMessage):
                raws = [item.message]
            elif isinstance(item, raw.types.FeedItemMessageGroup):
                raws = item.messages
            else:
                has_interest_categories = True
                continue

            for m in raws:
                messages.append(await types.Message._parse(client, m, users, chats, replies=0))

        return ForYouFeed(
            messages=messages,
            has_interest_categories=has_interest_categories,
            recommendation_id=feed.recommendation_id
        )
