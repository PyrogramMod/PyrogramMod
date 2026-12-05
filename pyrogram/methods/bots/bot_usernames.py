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
from pyrogram import raw


class BotUsernames:
    async def add_bot_username(
        self: "pyrogram.Client",
        bot: Union[int, str],
        username: str
    ) -> bool:
        """Add a username to a bot you own.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            bot (``int`` | ``str``):
                Unique identifier (int) or username (str) of the bot.

            username (``str``):
                The username to add, without the "@".

        Returns:
            ``bool``: True on success.

        Example:
            .. code-block:: python

                await app.add_bot_username("@mybot", "my_other_bot")
        """
        return await self.invoke(
            raw.functions.bots.AddUsername(
                bot=await self.resolve_peer(bot),
                username=username
            )
        )

    async def remove_bot_username(
        self: "pyrogram.Client",
        bot: Union[int, str],
        username: str
    ) -> bool:
        """Remove a username from a bot you own.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            bot (``int`` | ``str``):
                Unique identifier (int) or username (str) of the bot.

            username (``str``):
                The username to remove, without the "@".

        Returns:
            ``bool``: True on success.

        Example:
            .. code-block:: python

                await app.remove_bot_username("@mybot", "my_other_bot")
        """
        return await self.invoke(
            raw.functions.bots.RemoveUsername(
                bot=await self.resolve_peer(bot),
                username=username
            )
        )
