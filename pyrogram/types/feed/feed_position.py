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

from pyrogram import raw, utils
from ..object import Object


class FeedPosition(Object):
    """Position of a post in the news feed.

    Parameters:
        date (:py:obj:`~datetime.datetime`):
            Date of the post.

        chat_id (``int``):
            Unique identifier of the channel of the post.

        message_id (``int``):
            Identifier of the post.
    """

    def __init__(self, *, date: datetime, chat_id: int, message_id: int):
        super().__init__()

        self.date = date
        self.chat_id = chat_id
        self.message_id = message_id

    @staticmethod
    def _parse(position: raw.types.FeedPosition) -> "FeedPosition":
        return FeedPosition(
            date=utils.timestamp_to_datetime(position.date),
            chat_id=utils.get_peer_id(position.peer),
            message_id=position.id
        )

    def _to_raw(self) -> raw.types.FeedPosition:
        peer_type = utils.get_peer_type(self.chat_id)

        if peer_type == "user":
            peer = raw.types.PeerUser(user_id=self.chat_id)
        elif peer_type == "chat":
            peer = raw.types.PeerChat(chat_id=-self.chat_id)
        else:
            peer = raw.types.PeerChannel(channel_id=utils.get_channel_id(self.chat_id))

        return raw.types.FeedPosition(
            date=utils.datetime_to_timestamp(self.date),
            peer=peer,
            id=self.message_id
        )
