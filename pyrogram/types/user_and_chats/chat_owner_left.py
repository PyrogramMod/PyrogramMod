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

from typing import Optional

from pyrogram import raw, types
from ..object import Object


class ChatOwnerLeft(Object):
    """A service message about the owner of the chat leaving it.

    Parameters:
        new_owner (:obj:`~pyrogram.types.User`, *optional*):
            The user who will become the new owner if they accept; None if there is none.
    """

    def __init__(
        self, *,
        new_owner: Optional["types.User"] = None
    ):
        super().__init__()

        self.new_owner = new_owner

    @staticmethod
    def _parse(client, action: "raw.types.MessageActionNewCreatorPending", users: dict) -> "ChatOwnerLeft":
        return ChatOwnerLeft(new_owner=types.User._parse(client, users.get(action.new_creator_id)))
