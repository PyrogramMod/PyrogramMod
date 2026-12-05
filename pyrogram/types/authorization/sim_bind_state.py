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

from pyrogram import raw, utils
from ..object import Object
from ..update import Update


class SimBindState(Object, Update):
    """SIM binding state of the account.

    Parameters:
        is_bound (``bool``):
            A SIM card is bound to the account.

        is_primary (``bool``):
            This session is the primary one of the bound SIM card.

        is_weak (``bool``):
            The binding is weak.

        is_required (``bool``):
            Binding a SIM card is required.

        is_restricted (``bool``):
            The account is restricted until a SIM card is bound.

        until_date (:py:obj:`~datetime.datetime`, *optional*):
            When the current state expires.
    """

    def __init__(
        self, *,
        is_bound: bool,
        is_primary: bool,
        is_weak: bool,
        is_required: bool,
        is_restricted: bool,
        until_date: Optional[datetime] = None
    ):
        super().__init__()

        self.is_bound = is_bound
        self.is_primary = is_primary
        self.is_weak = is_weak
        self.is_required = is_required
        self.is_restricted = is_restricted
        self.until_date = until_date

    @staticmethod
    def _parse(state: raw.types.account.SimBindState) -> "SimBindState":
        return SimBindState(
            is_bound=bool(state.bound),
            is_primary=bool(state.primary),
            is_weak=bool(state.weak),
            is_required=bool(state.required),
            is_restricted=bool(state.restricted),
            until_date=utils.timestamp_to_datetime(state.until_date)
        )
