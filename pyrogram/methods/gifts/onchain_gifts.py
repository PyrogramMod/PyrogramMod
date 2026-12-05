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

from typing import Optional, Union

import pyrogram
from pyrogram import raw, types


class OnchainGifts:
    async def buy_star_gift_onchain(
        self: "pyrogram.Client",
        slug: str,
        expected_amount: int,
        chat_id: Optional[Union[int, str]] = None,
        message: Optional[str] = None,
        show_name: bool = None
    ) -> "types.GiftOnchainSalePayload":
        """Prepare the purchase of an onchain gift on sale.

        Telegram only prepares the transaction: sign and send it with your wallet.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            slug (``str``):
                Slug of the gift, e.g. ``"PlushPepe-1"``.

            expected_amount (``int``):
                Price you expect to pay, in nanotons. The purchase fails if the price changed.

            chat_id (``int`` | ``str``, *optional*):
                Unique identifier (int) or username (str) of who receives the gift. Defaults to you.

            message (``str``, *optional*):
                Text sent with the gift.

            show_name (``bool``, *optional*):
                Pass True to show your name to the receiver.

        Returns:
            :obj:`~pyrogram.types.GiftOnchainSalePayload`: The transaction to sign.

        Example:
            .. code-block:: python

                tx = await app.buy_star_gift_onchain("PlushPepe-1", 1_000_000_000)
        """
        r = await self.invoke(
            raw.functions.payments.BuyStarGiftOnchain(
                slug=slug,
                expected_amount=expected_amount,
                peer=await self.resolve_peer(chat_id) if chat_id is not None else None,
                message=raw.types.TextWithEntities(text=message, entities=[]) if message else None,
                show_name=show_name
            )
        )

        return types.GiftOnchainSalePayload._parse(r)

    async def cancel_star_gift_onchain_sale(
        self: "pyrogram.Client",
        slug: str
    ) -> "types.GiftOnchainSalePayload":
        """Prepare the removal of an onchain gift from sale.

        Telegram only prepares the transaction: sign and send it with your wallet.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            slug (``str``):
                Slug of the gift.

        Returns:
            :obj:`~pyrogram.types.GiftOnchainSalePayload`: The transaction to sign.

        Example:
            .. code-block:: python

                tx = await app.cancel_star_gift_onchain_sale("PlushPepe-1")
        """
        r = await self.invoke(raw.functions.payments.CancelStarGiftOnchainSale(slug=slug))

        return types.GiftOnchainSalePayload._parse(r)

    async def update_star_gift_onchain_price(
        self: "pyrogram.Client",
        slug: str,
        amount: int
    ) -> "types.GiftOnchainSalePayload":
        """Prepare the change of the price of an onchain gift on sale.

        Telegram only prepares the transaction: sign and send it with your wallet.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            slug (``str``):
                Slug of the gift.

            amount (``int``):
                New price in nanotons.

        Returns:
            :obj:`~pyrogram.types.GiftOnchainSalePayload`: The transaction to sign.

        Example:
            .. code-block:: python

                tx = await app.update_star_gift_onchain_price("PlushPepe-1", 2_000_000_000)
        """
        r = await self.invoke(raw.functions.payments.UpdateStarGiftOnchainPrice(slug=slug, amount=amount))

        return types.GiftOnchainSalePayload._parse(r)

    async def send_star_gift_onchain_offer(
        self: "pyrogram.Client",
        slug: str,
        amount: int,
        duration: int
    ) -> "types.GiftOnchainOfferTx":
        """Prepare an offer to buy an onchain gift.

        Telegram only prepares the transaction: sign and send it with your wallet.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            slug (``str``):
                Slug of the gift.

            amount (``int``):
                Offered price in nanotons.

            duration (``int``):
                Seconds the offer stays valid.

        Returns:
            :obj:`~pyrogram.types.GiftOnchainOfferTx`: The transaction to sign.

        Example:
            .. code-block:: python

                tx = await app.send_star_gift_onchain_offer("PlushPepe-1", 1_000_000_000, 86400)
        """
        r = await self.invoke(
            raw.functions.payments.SendStarGiftOnchainOffer(
                slug=slug,
                amount=amount,
                duration=duration,
                random_id=self.rnd_id()
            )
        )

        return types.GiftOnchainOfferTx._parse(r)

    async def accept_star_gift_onchain_offer(
        self: "pyrogram.Client",
        offer_message_id: int
    ) -> "types.GiftOnchainOfferTx":
        """Prepare the acceptance of an offer to buy your onchain gift.

        Telegram only prepares the transaction: sign and send it with your wallet.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            offer_message_id (``int``):
                Identifier of the message with the offer.

        Returns:
            :obj:`~pyrogram.types.GiftOnchainOfferTx`: The transaction to sign.

        Example:
            .. code-block:: python

                tx = await app.accept_star_gift_onchain_offer(offer_message_id)
        """
        r = await self.invoke(raw.functions.payments.AcceptStarGiftOnchainOffer(offer_msg_id=offer_message_id))

        return types.GiftOnchainOfferTx._parse(r)

    async def cancel_star_gift_onchain_offer(
        self: "pyrogram.Client",
        offer_message_id: int
    ) -> "types.GiftOnchainOfferTx":
        """Prepare the cancellation of an offer you made.

        Telegram only prepares the transaction: sign and send it with your wallet.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            offer_message_id (``int``):
                Identifier of the message with the offer.

        Returns:
            :obj:`~pyrogram.types.GiftOnchainOfferTx`: The transaction to sign.

        Example:
            .. code-block:: python

                tx = await app.cancel_star_gift_onchain_offer(offer_message_id)
        """
        r = await self.invoke(raw.functions.payments.CancelStarGiftOnchainOffer(offer_msg_id=offer_message_id))

        return types.GiftOnchainOfferTx._parse(r)

    async def decline_star_gift_onchain_offer(
        self: "pyrogram.Client",
        offer_message_id: int
    ) -> bool:
        """Decline an offer to buy your onchain gift.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            offer_message_id (``int``):
                Identifier of the message with the offer.

        Returns:
            ``bool``: True on success.

        Example:
            .. code-block:: python

                await app.decline_star_gift_onchain_offer(offer_message_id)
        """
        await self.invoke(raw.functions.payments.DeclineStarGiftOnchainOffer(offer_msg_id=offer_message_id))

        return True

    async def deposit_star_gift(
        self: "pyrogram.Client",
        chat_id: Union[int, str],
        slug: str,
        hide_sender: bool = None
    ) -> "types.GiftDepositPayload":
        """Prepare the deposit of a gift onchain.

        Telegram only prepares the transaction: sign and send it with your wallet.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            chat_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the owner of the gift.

            slug (``str``):
                Slug of the gift.

            hide_sender (``bool``, *optional*):
                Pass True to hide the sender.

        Returns:
            :obj:`~pyrogram.types.GiftDepositPayload`: The transaction to sign.

        Example:
            .. code-block:: python

                tx = await app.deposit_star_gift("me", "PlushPepe-1")
        """
        r = await self.invoke(
            raw.functions.payments.DepositStarGift(
                peer=await self.resolve_peer(chat_id),
                slug=slug,
                hide_sender=hide_sender
            )
        )

        return types.GiftDepositPayload._parse(r)

    async def display_star_gift(
        self: "pyrogram.Client",
        slug: str,
        chat_id: Optional[Union[int, str]] = None
    ) -> bool:
        """Show an onchain gift on a profile.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            slug (``str``):
                Slug of the gift.

            chat_id (``int`` | ``str``, *optional*):
                Unique identifier (int) or username (str) of the profile. Defaults to yours.

        Returns:
            ``bool``: True on success.

        Example:
            .. code-block:: python

                await app.display_star_gift("PlushPepe-1")
        """
        return await self.invoke(
            raw.functions.payments.DisplayStarGift(
                slug=slug,
                peer=await self.resolve_peer(chat_id) if chat_id is not None else None
            )
        )
