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


class GiftOnchainOfferTx(Object):
    """Transaction to sign and send to make, accept or cancel an onchain gift offer.

    Parameters:
        offer_id (``int``):
            Identifier of the offer.

        offer_address (``str``):
            Address of the offer contract.

        expires_at (:py:obj:`~datetime.datetime`):
            When the offer expires.

        destination (``str``):
            Address the transfer goes to.

        value (``int``):
            Amount in nanotons.

        mode (``int``):
            Send mode of the message.

        body (``bytes``):
            Body of the message.

        rent_budget (``int``, *optional*):
            Rent budget.

        execution_allowance (``int``, *optional*):
            Execution allowance.

        forward_amount (``int``, *optional*):
            Forward amount.

        fine (``int``, *optional*):
            Fine.
    """

    def __init__(
        self, *,
        offer_id: int,
        offer_address: str,
        expires_at: datetime,
        destination: str,
        value: int,
        mode: int,
        body: bytes,
        rent_budget: Optional[int],
        execution_allowance: Optional[int],
        forward_amount: Optional[int],
        fine: Optional[int]
    ):
        super().__init__()

        self.offer_id = offer_id
        self.offer_address = offer_address
        self.expires_at = expires_at
        self.destination = destination
        self.value = value
        self.mode = mode
        self.body = body
        self.rent_budget = rent_budget
        self.execution_allowance = execution_allowance
        self.forward_amount = forward_amount
        self.fine = fine

    @staticmethod
    def _parse(tx: "raw.types.payments.StarGiftOnchainOfferTx") -> "GiftOnchainOfferTx":
        return GiftOnchainOfferTx(
            offer_id=tx.offer_id,
            offer_address=tx.offer_address,
            expires_at=utils.timestamp_to_datetime(tx.expires_at),
            destination=tx.message.destination,
            value=tx.message.value,
            mode=tx.message.mode,
            body=tx.message.body,
            rent_budget=tx.rent_budget,
            execution_allowance=tx.execution_allowance,
            forward_amount=tx.forward_amount,
            fine=tx.fine
        )
