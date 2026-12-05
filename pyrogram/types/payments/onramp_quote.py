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

from pyrogram import raw, utils
from ..object import Object


class OnrampQuote(Object):
    """A quote to buy crypto currency. Amounts are decimal strings.

    Parameters:
        base_currency (``str``):
            Currency paid with.

        base_amount (``str``):
            Amount of the base currency.

        crypto_currency (``str``):
            Crypto currency bought.

        crypto_amount (``str``):
            Amount of the crypto currency.

        crypto_price (``str``):
            Price of one unit of crypto currency.

        fee_amount (``str``):
            Fee of the provider.

        extra_fee_amount (``str``):
            Extra fee.

        network_fee_amount (``str``):
            Network fee.

        total_amount (``str``):
            Total to pay.

        payment_method (``str``):
            Payment method.

        expires_date (:py:obj:`~datetime.datetime`):
            When the quote expires.
    """

    def __init__(
        self, *,
        base_currency: str,
        base_amount: str,
        crypto_currency: str,
        crypto_amount: str,
        crypto_price: str,
        fee_amount: str,
        extra_fee_amount: str,
        network_fee_amount: str,
        total_amount: str,
        payment_method: str,
        expires_date: datetime
    ):
        super().__init__()

        self.base_currency = base_currency
        self.base_amount = base_amount
        self.crypto_currency = crypto_currency
        self.crypto_amount = crypto_amount
        self.crypto_price = crypto_price
        self.fee_amount = fee_amount
        self.extra_fee_amount = extra_fee_amount
        self.network_fee_amount = network_fee_amount
        self.total_amount = total_amount
        self.payment_method = payment_method
        self.expires_date = expires_date

    @staticmethod
    def _parse(quote: "raw.types.OnrampQuote") -> "OnrampQuote":
        return OnrampQuote(
            base_currency=quote.base_currency,
            base_amount=quote.base_amount,
            crypto_currency=quote.crypto_currency,
            crypto_amount=quote.crypto_amount,
            crypto_price=quote.crypto_price,
            fee_amount=quote.fee_amount,
            extra_fee_amount=quote.extra_fee_amount,
            network_fee_amount=quote.network_fee_amount,
            total_amount=quote.total_amount,
            payment_method=quote.payment_method,
            expires_date=utils.timestamp_to_datetime(quote.expires_date)
        )
