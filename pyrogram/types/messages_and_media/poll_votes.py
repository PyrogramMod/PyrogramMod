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

from typing import List, Optional

import pyrogram
from pyrogram import raw, types
from ..object import Object


class PollVotes(Object):
    """A page of the votes of a poll.

    Parameters:
        count (``int``):
            Total number of votes.

        votes (List of :obj:`~pyrogram.types.PollVote`):
            The votes of this page.

        next_offset (``str``, *optional*):
            Pass it as ``offset`` to get the next page. None if this is the last one.
    """

    def __init__(self, *, count: int, votes: List["types.PollVote"], next_offset: Optional[str] = None):
        super().__init__()

        self.count = count
        self.votes = votes
        self.next_offset = next_offset

    @staticmethod
    def _parse(client: "pyrogram.Client", poll: "types.Poll", result: raw.types.messages.VotesList) -> "PollVotes":
        options = {o.data: i for i, o in enumerate(poll.options)}
        users = {u.id: u for u in result.users}
        chats = {c.id: c for c in result.chats}

        return PollVotes(
            count=result.count,
            votes=types.List(types.PollVote._parse(client, v, options, users, chats) for v in result.votes),
            next_offset=result.next_offset
        )
