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
from ..object import Object


class PollOption(Object):
    """Contains information about one answer option in a poll.

    Parameters:
        text (``str``):
            Option text, 1-100 characters.

        voter_count (``int``):
            Number of users that voted for this option.
            Equals to 0 until you vote.

        data (``bytes``):
            The data this poll option is holding.

        link (:obj:`~pyrogram.types.PollLink`, *optional*):
            Link attached as media to this poll option.

        added_by_id (``int``, *optional*):
            Unique identifier of the user or chat that added this option. None for the options of the creator.

        addition_date (:py:obj:`~datetime.datetime`, *optional*):
            When the option was added.
    """

    def __init__(
        self,
        *,
        client: "pyrogram.Client" = None,
        text: str,
        voter_count: int,
        data: bytes,
        link: Optional["pyrogram.types.PollLink"] = None,
        added_by_id: Optional[int] = None,
        addition_date: Optional[datetime] = None,
    ):
        super().__init__(client)

        self.text = text
        self.voter_count = voter_count
        self.data = data
        self.link = link
        self.added_by_id = added_by_id
        self.addition_date = addition_date
