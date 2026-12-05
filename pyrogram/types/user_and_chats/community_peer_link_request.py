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

from datetime import datetime
from typing import Optional

import pyrogram
from pyrogram import raw, types, utils
from ..object import Object


class CommunityPeerLinkRequest(Object):
    """A pending request to link a chat to a community.

    Parameters:
        chat (:obj:`~pyrogram.types.Chat`):
            The chat to link.

        requested_by (:obj:`~pyrogram.types.User`, *optional*):
            The user who asked for the link.

        date (:py:obj:`~datetime.datetime`):
            When the link was requested.

        is_visible (``bool``):
            The chat is visible in the community.
    """

    def __init__(
        self, *,
        chat: Optional["types.Chat"],
        requested_by: Optional["types.User"],
        date: datetime,
        is_visible: bool
    ):
        super().__init__()

        self.chat = chat
        self.requested_by = requested_by
        self.date = date
        self.is_visible = is_visible

    @staticmethod
    def _parse(client: "pyrogram.Client", request: raw.types.CommunityPeerRequest, users: dict, chats: dict):
        peer_id = utils.get_raw_peer_id(request.peer)
        peer = users.get(peer_id) if isinstance(request.peer, raw.types.PeerUser) else chats.get(peer_id)

        return CommunityPeerLinkRequest(
            chat=types.Chat._parse_chat(client, peer) if peer else None,
            requested_by=types.User._parse(client, users.get(request.requested_by)),
            date=utils.timestamp_to_datetime(request.date),
            is_visible=bool(request.visible)
        )
