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


class ShareTheme(Object):
    """Theme shown on the link-sharing screen of a chat.

    All fields are None for the default theme.

    Parameters:
        backdrop_id (``int``, *optional*):
            Identifier of the backdrop, see :meth:`~pyrogram.Client.get_share_theme_backdrops`.

        emojis (List of ``str``, *optional*):
            Emojis used in the backdrop pattern.

        gift (:obj:`~pyrogram.types.StarGift`, *optional*):
            Gift used as theme.
    """

    def __init__(
        self, *,
        backdrop_id: Optional[int] = None,
        emojis: Optional[List[str]] = None,
        gift: Optional["types.StarGift"] = None
    ):
        super().__init__()

        self.backdrop_id = backdrop_id
        self.emojis = emojis
        self.gift = gift

    @staticmethod
    async def _parse(client: "pyrogram.Client", theme: "raw.base.ShareTheme") -> "ShareTheme":
        if isinstance(theme, raw.types.ShareThemeEmojiBackdrop):
            return ShareTheme(
                backdrop_id=theme.backdrop_id,
                emojis=[r.emoticon for r in theme.emojis or [] if isinstance(r, raw.types.ReactionEmoji)] or None
            )

        if isinstance(theme, raw.types.ShareThemeGift):
            return ShareTheme(gift=await types.StarGift._parse(client, theme.stargift))

        return ShareTheme()
