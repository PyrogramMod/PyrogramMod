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
from pyrogram import raw
from pyrogram.utils import compute_password_check


class Withdraw:
    async def _get_tmp_password(self: "pyrogram.Client", password: str) -> bytes:
        r = await self.invoke(raw.functions.account.GetPassword())
        tmp = await self.invoke(
            raw.functions.account.GetTmpPassword(
                password=compute_password_check(r, password),
                period=60
            )
        )

        return tmp.tmp_password

    async def withdraw_star_gift(
        self: "pyrogram.Client",
        slug: str,
        password: str,
        keep_on_profile: bool = None
    ) -> bool:
        """Withdraw a gift to the blockchain.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            slug (``str``):
                Slug of the gift, e.g. ``"PlushPepe-1"``.

            password (``str``):
                Your cloud password.

            keep_on_profile (``bool``, *optional*):
                Pass True to keep the gift shown on your profile.

        Returns:
            ``bool``: True on success.

        Example:
            .. code-block:: python

                await app.withdraw_star_gift("PlushPepe-1", "my password")
        """
        return await self.invoke(
            raw.functions.payments.WithdrawStarGift(
                stargift=raw.types.InputSavedStarGiftSlug(slug=slug),
                tmp_password=await self._get_tmp_password(password),
                keep_on_profile=keep_on_profile
            )
        )

    async def withdraw_stars_revenue_to_wallet(
        self: "pyrogram.Client",
        chat_id: Union[int, str],
        password: str,
        ton: bool = None,
        amount: Optional[int] = None
    ) -> bool:
        """Withdraw the revenue of a chat to your wallet.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            chat_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the chat that earned the revenue.

            password (``str``):
                Your cloud password.

            ton (``bool``, *optional*):
                Pass True to withdraw TON instead of Stars.

            amount (``int``, *optional*):
                Amount to withdraw. Pass None to withdraw everything.

        Returns:
            ``bool``: True on success.

        Example:
            .. code-block:: python

                await app.withdraw_stars_revenue_to_wallet(chat_id, "my password", ton=True)
        """
        return await self.invoke(
            raw.functions.payments.WithdrawStarsRevenueToWallet(
                peer=await self.resolve_peer(chat_id),
                tmp_password=await self._get_tmp_password(password),
                ton=ton,
                amount=amount
            )
        )
