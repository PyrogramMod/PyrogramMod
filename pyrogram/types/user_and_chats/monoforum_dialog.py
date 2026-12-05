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

import pyrogram
from pyrogram import raw, types, utils
from ..object import Object


class MonoforumDialog(Object):
    """A per-sender sublist of a monoforum channel.

    Parameters:
        chat (:obj:`~pyrogram.types.Chat`):
            The sender of the sublist.

        top_message (:obj:`~pyrogram.types.Message`, *optional*):
            The last message of the sublist.

        is_pinned (``bool``):
            The sublist is pinned.

        unread_count (``int``):
            Number of unread messages.

        unread_reactions_count (``int``):
            Number of unread reactions.

        read_inbox_max_id (``int``):
            Identifier of the last read incoming message.

        read_outbox_max_id (``int``):
            Identifier of the last read outgoing message.

        is_marked_unread (``bool``):
            The sublist was marked as unread.
    """

    def __init__(
        self, *,
        chat: Optional["types.Chat"],
        top_message: Optional["types.Message"],
        is_pinned: bool,
        unread_count: int,
        unread_reactions_count: int,
        read_inbox_max_id: int,
        read_outbox_max_id: int,
        is_marked_unread: bool
    ):
        super().__init__()

        self.chat = chat
        self.top_message = top_message
        self.is_pinned = is_pinned
        self.unread_count = unread_count
        self.unread_reactions_count = unread_reactions_count
        self.read_inbox_max_id = read_inbox_max_id
        self.read_outbox_max_id = read_outbox_max_id
        self.is_marked_unread = is_marked_unread

    @staticmethod
    async def _parse(
        client: "pyrogram.Client",
        dialog: "raw.base.SavedDialog",
        messages: dict,
        users: dict,
        chats: dict
    ) -> "MonoforumDialog":
        peer_id = utils.get_raw_peer_id(dialog.peer)
        peer = users.get(peer_id) if isinstance(dialog.peer, raw.types.PeerUser) else chats.get(peer_id)
        message = messages.get(dialog.top_message)

        return MonoforumDialog(
            chat=types.Chat._parse_chat(client, peer) if peer else None,
            top_message=await types.Message._parse(client, message, users, chats, replies=0) if message else None,
            is_pinned=bool(getattr(dialog, "pinned", False)),
            unread_count=getattr(dialog, "unread_count", 0),
            unread_reactions_count=getattr(dialog, "unread_reactions_count", 0),
            read_inbox_max_id=getattr(dialog, "read_inbox_max_id", 0),
            read_outbox_max_id=getattr(dialog, "read_outbox_max_id", 0),
            is_marked_unread=bool(getattr(dialog, "unread_mark", False))
        )
