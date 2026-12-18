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
from pyrogram import raw, types, utils
from ..object import Object


class CollectibleInfo(Object):
    """Information about a collectible username or phone number sold on Fragment.

    Parameters:
        purchase_date (:py:obj:`~datetime.datetime`):
            Date the collectible was bought.

        currency (``str``):
            Fiat currency of the purchase.

        amount (``int``):
            Price in the smallest units of *currency*.

        crypto_currency (``str``):
            Cryptocurrency of the purchase.

        crypto_amount (``int``):
            Price in the smallest units of *crypto_currency*.

        url (``str``):
            Link to the collectible on Fragment.

        is_bot_allowed (``bool``, *optional*):
            True, if the collectible can be assigned to a bot.

        is_assigned_to_my_wallet (``bool``, *optional*):
            True, if the collectible is in your wallet.

        backdrop (:obj:`~pyrogram.types.ShareThemeBackdrop`, *optional*):
            Backdrop of the collectible.

        assigned_to (:obj:`~pyrogram.types.Chat`, *optional*):
            User, bot or chat the collectible is assigned to.

        owner_address (``str``, *optional*):
            TON address of the owner.
    """

    def __init__(
        self, *,
        purchase_date: datetime,
        currency: str,
        amount: int,
        crypto_currency: str,
        crypto_amount: int,
        url: str,
        is_bot_allowed: Optional[bool] = None,
        is_assigned_to_my_wallet: Optional[bool] = None,
        backdrop: Optional["types.ShareThemeBackdrop"] = None,
        assigned_to: Optional["types.Chat"] = None,
        owner_address: Optional[str] = None
    ):
        super().__init__()

        self.purchase_date = purchase_date
        self.currency = currency
        self.amount = amount
        self.crypto_currency = crypto_currency
        self.crypto_amount = crypto_amount
        self.url = url
        self.is_bot_allowed = is_bot_allowed
        self.is_assigned_to_my_wallet = is_assigned_to_my_wallet
        self.backdrop = backdrop
        self.assigned_to = assigned_to
        self.owner_address = owner_address

    @staticmethod
    def _parse(client: "pyrogram.Client", info: "raw.types.fragment.CollectibleInfo") -> "CollectibleInfo":
        users = {u.id: u for u in info.users}
        chats = {c.id: c for c in info.chats}

        return CollectibleInfo(
            purchase_date=utils.timestamp_to_datetime(info.purchase_date),
            currency=info.currency,
            amount=info.amount,
            crypto_currency=info.crypto_currency,
            crypto_amount=info.crypto_amount,
            url=info.url,
            is_bot_allowed=info.bot_allowed or None,
            is_assigned_to_my_wallet=info.assigned_to_my_wallet or None,
            backdrop=types.ShareThemeBackdrop._parse(info.backdrop) if info.backdrop else None,
            assigned_to=utils.parse_peer_chat(client, info.assigned_to, users, chats) if info.assigned_to else None,
            owner_address=info.owner_address
        )


class CollectibleAssignment(Object):
    """Result of assigning a collectible username.

    Parameters:
        is_assigned (``bool``):
            True, if the username was assigned. False if a TON transfer from your wallet must complete it.

        nft_address (``str``, *optional*):
            Address of the username NFT to send the transfer to.

        payload (``bytes``, *optional*):
            Payload of the transfer.

        amount (``int``, *optional*):
            Amount of the transfer, in nanotons.
    """

    def __init__(
        self, *,
        is_assigned: bool,
        nft_address: Optional[str] = None,
        payload: Optional[bytes] = None,
        amount: Optional[int] = None
    ):
        super().__init__()

        self.is_assigned = is_assigned
        self.nft_address = nft_address
        self.payload = payload
        self.amount = amount

    @staticmethod
    def _parse(result: "raw.base.fragment.AssignUsernameResult") -> "CollectibleAssignment":
        if isinstance(result, raw.types.fragment.AssignUsernameResultWallet):
            return CollectibleAssignment(
                is_assigned=False,
                nft_address=result.nft_address,
                payload=result.payload,
                amount=result.amount
            )

        return CollectibleAssignment(is_assigned=True)
