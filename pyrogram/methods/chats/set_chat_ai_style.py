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

from typing import Optional, Union

import pyrogram
from pyrogram import raw


class SetChatAiStyle:
    async def set_chat_ai_style(
        self: "pyrogram.Client",
        chat_id: Union[int, str],
        emojify: bool = None,
        proofread: bool = None,
        tone: Optional[str] = None,
        tone_slug: Optional[str] = None,
        to_lang: Optional[str] = None
    ) -> bool:
        """Set how the AI composer rewrites your messages in a chat.

        Pass no style option to remove the style of the chat.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            chat_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the target chat.

            emojify (``bool``, *optional*):
                Pass True to add emojis.

            proofread (``bool``, *optional*):
                Pass True to fix mistakes.

            tone (``str``, *optional*):
                Name of a default tone.

            tone_slug (``str``, *optional*):
                Slug of a custom tone. Ignored if *tone* is set.

            to_lang (``str``, *optional*):
                Language code to translate to.

        Returns:
            ``bool``: True on success.

        Example:
            .. code-block:: python

                await app.set_chat_ai_style(chat_id, proofread=True, to_lang="en")
        """
        if tone:
            tone_obj = raw.types.InputAiComposeToneDefault(tone=tone)
        elif tone_slug:
            tone_obj = raw.types.InputAiComposeToneSlug(slug=tone_slug)
        else:
            tone_obj = None

        style = None

        if emojify or proofread or tone_obj or to_lang:
            style = raw.types.InputAiComposeStyle(
                emojify=emojify,
                proofread=proofread,
                tone=tone_obj,
                to_lang=to_lang
            )

        return await self.invoke(
            raw.functions.aicompose.SetChatStyle(
                peer=await self.resolve_peer(chat_id),
                style=style
            )
        )
