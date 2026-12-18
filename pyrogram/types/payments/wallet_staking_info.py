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


class WalletStakingInfo(Object):
    """TON staking state of the Telegram wallet. Amounts are in nanotons.

    Parameters:
        halted (``bool``):
            Staking is halted.

        deposits_closed (``bool``):
            New deposits are closed.

        apr (``float``):
            Annual percentage rate.

        staked (``int``):
            Staked amount.

        available (``int``):
            Amount available to stake.

        pending_ton (``int``):
            Amount waiting to be withdrawn.

        round_closes_at (:py:obj:`~datetime.datetime`):
            When the current round closes.

        daily_profit (``int``, *optional*):
            Expected profit per day.

        monthly_profit (``int``, *optional*):
            Expected profit per month.

        earned_total (``int``, *optional*):
            Total profit earned so far.
    """

    def __init__(
        self, *,
        halted: bool,
        deposits_closed: bool,
        apr: float,
        staked: int,
        available: int,
        pending_ton: int,
        round_closes_at: datetime,
        daily_profit: Optional[int] = None,
        monthly_profit: Optional[int] = None,
        earned_total: Optional[int] = None
    ):
        super().__init__()

        self.halted = halted
        self.deposits_closed = deposits_closed
        self.apr = apr
        self.staked = staked
        self.available = available
        self.pending_ton = pending_ton
        self.round_closes_at = round_closes_at
        self.daily_profit = daily_profit
        self.monthly_profit = monthly_profit
        self.earned_total = earned_total

    @staticmethod
    def _parse(info: raw.types.WalletStakingInfo) -> "WalletStakingInfo":
        return WalletStakingInfo(
            halted=bool(info.halted),
            deposits_closed=bool(info.deposits_closed),
            apr=info.apr,
            staked=info.staked,
            available=info.available,
            pending_ton=info.pending_ton,
            round_closes_at=utils.timestamp_to_datetime(info.round_closes_at),
            daily_profit=info.daily_profit,
            monthly_profit=info.monthly_profit,
            earned_total=info.earned_total
        )
