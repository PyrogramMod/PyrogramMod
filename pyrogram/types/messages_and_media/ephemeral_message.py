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


class EphemeralMessage(Object):
    """A message shown only to one member of a chat, sent by a bot.

    Ephemeral messages are not guaranteed to be delivered and may disappear after some time.

    Parameters:
        id (``int``):
            Identifier of the ephemeral message, valid for the chat and the receiver.

        receiver_id (``int``):
            Unique identifier of the user who sees the message.

        message (:obj:`~pyrogram.types.Message`):
            Content of the message (text, entities, media, rich message, reply markup, sender, chat).

        welcome (``bool``, *optional*):
            True, if the message is a welcome message.

        anchor_message_id (``int``, *optional*):
            Identifier of the message the ephemeral message is anchored to.

        top_message_id (``int``, *optional*):
            Identifier of the message thread the message belongs to.

        chat_instance (``int``, *optional*):
            Identifier of the chat instance the message was shown in.
    """

    def __init__(
        self, *,
        client: "pyrogram.Client" = None,
        id: int,
        receiver_id: int,
        message: "types.Message",
        welcome: Optional[bool] = None,
        anchor_message_id: Optional[int] = None,
        top_message_id: Optional[int] = None,
        chat_instance: Optional[int] = None
    ):
        super().__init__(client)

        self.id = id
        self.receiver_id = receiver_id
        self.message = message
        self.welcome = welcome
        self.anchor_message_id = anchor_message_id
        self.top_message_id = top_message_id
        self.chat_instance = chat_instance

    @staticmethod
    async def _parse(
        client: "pyrogram.Client",
        message: "raw.types.EphemeralMessage",
        users: dict,
        chats: dict
    ) -> "EphemeralMessage":
        from_id = message.from_id
        if from_id is not None and utils.get_raw_peer_id(from_id) not in {**users, **chats}:
            from_id = None  # welcome messages come without their senders

        as_message = raw.types.Message(
            id=message.id,
            peer_id=message.peer_id or raw.types.PeerUser(user_id=message.receiver_id),
            date=message.date,
            message=message.message,
            out=message.out,
            from_id=from_id,
            media=message.media,
            entities=message.entities,
            reply_markup=message.reply_markup,
            reply_to=message.reply_to,
            rich_message=message.rich_message,
            noforwards=message.noforwards,
            invert_media=message.invert_media,
            transcribed=message.transcribed,
            transcription_timestamps=message.transcription_timestamps
        )

        return EphemeralMessage(
            client=client,
            id=message.id,
            receiver_id=message.receiver_id,
            message=await types.Message._parse(client, as_message, users, chats),
            welcome=message.welcome or None,
            anchor_message_id=message.anchor_msg_id,
            top_message_id=message.top_msg_id,
            chat_instance=message.chat_instance
        )
