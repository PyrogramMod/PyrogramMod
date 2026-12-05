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
from pyrogram import raw, types, utils
from ..object import Object


class CommunityParticipantChats(Object):
    """Chats of a community joined by a participant.

    Parameters:
        creator_chats (List of :obj:`~pyrogram.types.Chat`):
            Chats created by the participant.

        joined_chats (List of :obj:`~pyrogram.types.Chat`):
            Chats joined by the participant.
    """

    def __init__(self, *, creator_chats: List["types.Chat"], joined_chats: List["types.Chat"]):
        super().__init__()

        self.creator_chats = creator_chats
        self.joined_chats = joined_chats

    @staticmethod
    def _parse(
        client: "pyrogram.Client",
        result: raw.types.communities.ParticipantJoinedChats
    ) -> "CommunityParticipantChats":
        chats = {c.id: c for c in result.chats}
        chats.update({u.id: u for u in result.users})

        def parse(ids):
            return types.List(
                types.Chat._parse_chat(client, chats[i])
                for i in ids
                if i in chats
            )

        return CommunityParticipantChats(
            creator_chats=parse(result.creator_chat_ids),
            joined_chats=parse(result.joined_chat_ids)
        )
