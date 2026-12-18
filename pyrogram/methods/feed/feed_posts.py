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

from typing import List, Optional, Tuple, Union

import pyrogram
from pyrogram import raw, types
from pyrogram.types.messages_and_media.message import Str


class FeedPosts:
    async def like_post(
        self: "pyrogram.Client",
        chat_id: Union[int, str],
        message_id: int
    ) -> bool:
        """Like a post of the feed.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            chat_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the channel.

            message_id (``int``):
                Identifier of the post.

        Returns:
            ``bool``: True on success.

        Example:
            .. code-block:: python

                await app.like_post(chat_id, message_id)
        """
        return await self.invoke(
            raw.functions.feed.LikePost(peer=await self.resolve_peer(chat_id), msg_id=message_id)
        )

    async def dislike_post(
        self: "pyrogram.Client",
        chat_id: Union[int, str],
        message_id: int
    ) -> bool:
        """Dislike a post of the feed, so that fewer similar posts are shown.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            chat_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the channel.

            message_id (``int``):
                Identifier of the post.

        Returns:
            ``bool``: True on success.

        Example:
            .. code-block:: python

                await app.dislike_post(chat_id, message_id)
        """
        return await self.invoke(
            raw.functions.feed.DislikePost(peer=await self.resolve_peer(chat_id), msg_id=message_id)
        )

    async def report_feed_event(
        self: "pyrogram.Client",
        chat_id: Union[int, str],
        message_id: int,
        action: str,
        surface: str,
        recommendation_id: Optional[int] = None,
        recommendation_rank: Optional[int] = None,
        recommendation_role: Optional[str] = None,
        kind: Optional[str] = None,
        duration_ms: Optional[int] = None,
        event_time: Optional[int] = None
    ) -> bool:
        """Send a feed event (view, click and so on) to Telegram.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            chat_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the channel of the post.

            message_id (``int``):
                Identifier of the post.

            action (``str``):
                What happened, e.g. ``"view"``.

            surface (``str``):
                Where it happened, e.g. ``"for_you"``.

            recommendation_id (``int``, *optional*):
                ``recommendation_id`` of :obj:`~pyrogram.types.ForYouFeed`.

            recommendation_rank (``int``, *optional*):
                Position of the post in the recommendation.

            recommendation_role (``str``, *optional*):
                Role of the post in the recommendation.

            kind (``str``, *optional*):
                Kind of the event.

            duration_ms (``int``, *optional*):
                Duration of the event in milliseconds.

            event_time (``int``, *optional*):
                Unix time of the event.

        Returns:
            ``bool``: True on success.
        """
        return await self.invoke(
            raw.functions.messages.ReportFeedEvents(
                events=[
                    raw.types.InputFeedEvent(
                        peer=await self.resolve_peer(chat_id),
                        msg_id=message_id,
                        action=action,
                        surface=surface,
                        recommendation_id=recommendation_id,
                        recommendation_rank=recommendation_rank,
                        recommendation_role=recommendation_role,
                        kind=kind,
                        duration_ms=duration_ms,
                        event_time=event_time,
                        random_id=self.rnd_id()
                    )
                ]
            )
        )

    async def translate_feed_posts(
        self: "pyrogram.Client",
        posts: List[Union[Tuple[Union[int, str], int], str]],
        to_language: str
    ) -> List[str]:
        """Translate posts of the feed.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            posts (List of ``tuple`` | ``str``):
                Posts to translate. Pass a (chat_id, message_id) pair for a post of a channel,
                or a string to translate a text.

            to_language (``str``):
                Language code to translate to.

        Returns:
            List of ``str``: The translated texts, in the same order. Each one has the ``entities``,
            ``html`` and ``markdown`` attributes.

        Example:
            .. code-block:: python

                texts = await app.translate_feed_posts([(chat_id, message_id), "Ciao"], "en")
        """
        input_posts = [
            raw.types.InputFeedPostText(text=raw.types.TextWithEntities(text=p, entities=[]))
            if isinstance(p, str)
            else raw.types.InputFeedPost(peer=await self.resolve_peer(p[0]), msg_id=p[1])
            for p in posts
        ]

        r = await self.invoke(raw.functions.feed.TranslatePosts(posts=input_posts, to_lang=to_language))

        return types.List(
            Str(t.text).init(
                types.List(e for e in (types.MessageEntity._parse(self, e, {}) for e in t.entities) if e)
            )
            for t in r.result
        )
