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

from pyrogram import raw
from ..object import Object


class SimBindChallenge(Object):
    """Challenge to bind a SIM card to the account by sending a message from it.

    Parameters:
        token (``str``):
            Token to pass to :meth:`~pyrogram.Client.confirm_sim_bind_outbound`.

        expires (``int``):
            Unix time when the challenge expires.

        numbers (List of ``str``):
            Phone numbers the message can be sent to.
    """

    def __init__(self, *, token: str, expires: int, numbers: List[str]):
        super().__init__()

        self.token = token
        self.expires = expires
        self.numbers = numbers

    @staticmethod
    def _parse(challenge: raw.types.account.SimBindChallenge) -> "SimBindChallenge":
        return SimBindChallenge(
            token=challenge.token,
            expires=challenge.expires,
            numbers=challenge.numbers
        )
