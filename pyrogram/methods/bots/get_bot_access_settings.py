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

from typing import Union

import pyrogram
from pyrogram import raw, types


class GetBotAccessSettings:
    async def get_bot_access_settings(
        self: "pyrogram.Client",
        bot: Union[int, str]
    ) -> "types.BotAccessSettings":
        """Get the access settings of a bot.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            bot (``int`` | ``str``):
                Unique identifier (int) or username (str) of the bot.

        Returns:
            :obj:`~pyrogram.types.BotAccessSettings`: The bot access settings.

        Example:
            .. code-block:: python

                settings = await app.get_bot_access_settings("@mybot")
                print(settings.restricted, settings.add_users)
        """

        peer = await self.resolve_peer(bot)
        if isinstance(peer, raw.types.InputPeerUser):
            peer = raw.types.InputUser(user_id=peer.user_id, access_hash=peer.access_hash)

        r = await self.invoke(
            raw.functions.bots.GetAccessSettings(
                bot=peer
            )
        )

        return types.BotAccessSettings._parse(self, r)
