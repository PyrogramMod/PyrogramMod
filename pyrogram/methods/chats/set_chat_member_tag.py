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


class SetChatMemberTag:
    async def set_chat_member_tag(
        self: "pyrogram.Client",
        chat_id: Union[int, str],
        user_id: Union[int, str],
        tag: str = ""
    ) -> bool:
        """Change the tag of a member of a group or supergroup.

        The tag is shown next to the name of the member in the chat.

        .. include:: /_includes/usable-by/users-bots.rst

        Parameters:
            chat_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the target chat.

            user_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the member.

            tag (``str``, *optional*):
                The new tag. Pass an empty string to remove it.

        Returns:
            ``bool``: True on success.

        Example:
            .. code-block:: python

                await app.set_chat_member_tag(chat_id, user_id, "Moderator")
        """
        await self.invoke(
            raw.functions.messages.EditChatParticipantRank(
                peer=await self.resolve_peer(chat_id),
                participant=await self.resolve_peer(user_id),
                rank=tag
            )
        )

        return True
