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
from ..object import Object


class BotAccessSettings(Object):
    """Access settings of a bot.

    Parameters:
        restricted (``bool``):
            The bot can be used only by the users in *add_users*.

        add_users (List of :obj:`~pyrogram.types.User`):
            Users allowed to use the bot.
    """

    def __init__(self, *, restricted: bool, add_users: List["types.User"]):
        super().__init__()

        self.restricted = restricted
        self.add_users = add_users

    @staticmethod
    def _parse(client: "pyrogram.Client", settings: raw.types.bots.AccessSettings) -> "BotAccessSettings":
        return BotAccessSettings(
            restricted=bool(settings.restricted),
            add_users=types.List(types.User._parse(client, u) for u in settings.add_users or [])
        )
