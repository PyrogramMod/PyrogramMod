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

from typing import List, Optional, Union

import pyrogram
from pyrogram import raw, types, utils


class FeedSettings:
    async def get_feed_settings(
        self: "pyrogram.Client"
    ) -> "types.FeedSettings":
        """Get the settings of the news feed.

        .. include:: /_includes/usable-by/users.rst

        Returns:
            :obj:`~pyrogram.types.FeedSettings`: The feed settings.

        Example:
            .. code-block:: python

                settings = await app.get_feed_settings()
                print(settings.open_added)
        """
        r = await self.invoke(raw.functions.feed.GetSettings())

        return types.FeedSettings._parse(r)

    async def set_for_you_feed_settings(
        self: "pyrogram.Client",
        translate_to_lang: Optional[str] = None,
        do_not_translate_langs: Optional[List[str]] = None
    ) -> "types.FeedSettings":
        """Change the translation settings of the "For You" feed.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            translate_to_lang (``str``, *optional*):
                Language code posts are translated to.

            do_not_translate_langs (List of ``str``, *optional*):
                Language codes that are never translated.

        Returns:
            :obj:`~pyrogram.types.FeedSettings`: The updated feed settings.

        Example:
            .. code-block:: python

                await app.set_for_you_feed_settings("en", ["it"])
        """
        r = await self.invoke(
            raw.functions.feed.SetForYouSettings(
                translate_to_lang=translate_to_lang,
                do_not_translate_langs=do_not_translate_langs
            )
        )

        return types.FeedSettings._parse(r)

    async def set_feed_selected_tab(
        self: "pyrogram.Client",
        open_added: bool
    ) -> "types.FeedSettings":
        """Choose which feed tab is opened by default.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            open_added (``bool``):
                Pass True to open the tab of the added channels, False for the other one.

        Returns:
            :obj:`~pyrogram.types.FeedSettings`: The updated feed settings.

        Example:
            .. code-block:: python

                await app.set_feed_selected_tab(True)
        """
        r = await self.invoke(raw.functions.feed.SetSelectedTab(open_added=open_added))

        return types.FeedSettings._parse(r)

    async def set_feed_expanded_view(
        self: "pyrogram.Client",
        expanded_view: bool
    ) -> "types.FeedSettings":
        """Show the posts of the feed expanded or compact.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            expanded_view (``bool``):
                Pass True to show the posts expanded, False for the compact view.

        Returns:
            :obj:`~pyrogram.types.FeedSettings`: The updated feed settings.

        Example:
            .. code-block:: python

                await app.set_feed_expanded_view(True)
        """
        r = await self.invoke(raw.functions.feed.SetExpandedView(expanded_view=expanded_view))

        return types.FeedSettings._parse(r)

    async def set_feed_channel_hidden(
        self: "pyrogram.Client",
        chat_id: Union[int, str],
        hidden: bool
    ) -> bool:
        """Hide a channel from the feed, or show it again.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            chat_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the channel.

            hidden (``bool``):
                Pass True to hide the channel, False to show it again.

        Returns:
            ``bool``: True on success.

        Example:
            .. code-block:: python

                await app.set_feed_channel_hidden(chat_id, True)
        """
        return await self.invoke(
            raw.functions.feed.SetChannelHidden(
                channel=await self.resolve_peer(chat_id),
                hidden=hidden
            )
        )

    async def get_hidden_feed_channels(
        self: "pyrogram.Client",
        query: Optional[str] = None,
        limit: int = 100
    ) -> List["types.Chat"]:
        """Get the channels hidden from the feed.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            query (``str``, *optional*):
                Text to search for.

            limit (``int``, *optional*):
                Maximum number of channels to return.

        Returns:
            List of :obj:`~pyrogram.types.Chat`: The hidden channels.

        Example:
            .. code-block:: python

                for chat in await app.get_hidden_feed_channels():
                    print(chat.title)
        """
        offset = ""
        peers = []
        chats = {}

        while len(peers) < limit:
            r = await self.invoke(
                raw.functions.feed.GetHiddenChannels(query=query, offset=offset, limit=min(limit - len(peers), 100))
            )

            chats.update({c.id: c for c in r.chats})
            chats.update({u.id: u for u in r.users})
            peers.extend(i.peer for i in r.items)

            if not r.items or not r.next_offset:
                break

            offset = r.next_offset

        return types.List(
            types.Chat._parse_chat(self, chats[utils.get_raw_peer_id(p)])
            for p in peers[:limit]
            if utils.get_raw_peer_id(p) in chats
        )
