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
from typing import Dict, List, Optional

from pyrogram import raw
from ..object import Object


class OnrampAvailability(Object):
    """Whether a provider is available to the user.

    Parameters:
        is_allowed (``bool``):
            The provider can be used.

        is_buy_allowed (``bool``):
            Buying is allowed.

        country_code (``str``):
            Country of the user.

        state (``str``, *optional*):
            State of the user.

        payment_methods (``dict``):
            Payment methods and whether each one is available.
    """

    def __init__(
        self, *,
        is_allowed: bool,
        is_buy_allowed: bool,
        country_code: str,
        state: Optional[str],
        payment_methods: Dict[str, bool]
    ):
        super().__init__()

        self.is_allowed = is_allowed
        self.is_buy_allowed = is_buy_allowed
        self.country_code = country_code
        self.state = state
        self.payment_methods = payment_methods

    @staticmethod
    def _parse(availability: "raw.types.OnrampAvailability") -> "OnrampAvailability":
        return OnrampAvailability(
            is_allowed=bool(availability.allowed),
            is_buy_allowed=bool(availability.buy_allowed),
            country_code=availability.country_code,
            state=availability.state,
            payment_methods={m.payment_method: bool(m.available) for m in availability.methods}
        )
