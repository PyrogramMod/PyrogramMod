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


class OnrampLimits(Object):
    """Limits of a provider. Amounts are decimal strings.

    Parameters:
        base_currency (``str``):
            Currency paid with.

        base_min_amount (``str``):
            Minimum amount of the base currency.

        base_max_amount (``str``):
            Maximum amount of the base currency.

        crypto_min_amount (``str``):
            Minimum amount of the crypto currency.

        crypto_max_amount (``str``):
            Maximum amount of the crypto currency.

        payment_method (``str``):
            Payment method.
    """

    def __init__(
        self, *,
        base_currency: str,
        base_min_amount: str,
        base_max_amount: str,
        crypto_min_amount: str,
        crypto_max_amount: str,
        payment_method: str
    ):
        super().__init__()

        self.base_currency = base_currency
        self.base_min_amount = base_min_amount
        self.base_max_amount = base_max_amount
        self.crypto_min_amount = crypto_min_amount
        self.crypto_max_amount = crypto_max_amount
        self.payment_method = payment_method

    @staticmethod
    def _parse(limits: "raw.types.OnrampLimits") -> "OnrampLimits":
        return OnrampLimits(
            base_currency=limits.base_currency,
            base_min_amount=limits.base_min_amount,
            base_max_amount=limits.base_max_amount,
            crypto_min_amount=limits.crypto_min_amount,
            crypto_max_amount=limits.crypto_max_amount,
            payment_method=limits.payment_method
        )
