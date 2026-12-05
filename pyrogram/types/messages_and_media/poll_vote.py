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
from typing import List, Optional

import pyrogram
from pyrogram import raw, types, utils
from ..object import Object


class PollVote(Object):
    """A vote of a user in a poll.

    Parameters:
        chat (:obj:`~pyrogram.types.Chat`, *optional*):
            The voter.

        option_ids (List of ``int``):
            0-based identifiers of the chosen options. Empty if Telegram did not tell which.

        date (:py:obj:`~datetime.datetime`):
            When the vote was cast.
    """

    def __init__(
        self, *,
        chat: Optional["types.Chat"],
        option_ids: List[int],
        date: datetime
    ):
        super().__init__()

        self.chat = chat
        self.option_ids = option_ids
        self.date = date

    @staticmethod
    def _parse(client: "pyrogram.Client", vote: "raw.base.MessagePeerVote", options: dict, users: dict, chats: dict):
        peer_id = utils.get_raw_peer_id(vote.peer)
        peer = users.get(peer_id) if isinstance(vote.peer, raw.types.PeerUser) else chats.get(peer_id)

        if isinstance(vote, raw.types.MessagePeerVote):
            chosen = [vote.option]
        elif isinstance(vote, raw.types.MessagePeerVoteMultiple):
            chosen = vote.options
        else:
            chosen = []

        return PollVote(
            chat=types.Chat._parse_chat(client, peer) if peer else None,
            option_ids=[options[o] for o in chosen if o in options],
            date=utils.timestamp_to_datetime(vote.date)
        )
