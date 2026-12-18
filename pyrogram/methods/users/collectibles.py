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
from typing import Union

import pyrogram
from pyrogram import raw, types


class Collectibles:
    async def get_collectible_info(
        self: "pyrogram.Client",
        username: str = None,
        phone_number: str = None
    ) -> "types.CollectibleInfo":
        """Get information about a collectible username or phone number sold on Fragment.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            username (``str``, *optional*):
                The collectible username, without "@".

            phone_number (``str``, *optional*):
                The collectible phone number. Pass it instead of *username*.

        Returns:
            :obj:`~pyrogram.types.CollectibleInfo`: Information about the collectible.

        Example:
            .. code-block:: python

                info = await app.get_collectible_info("durov")
                print(info.amount, info.currency)
        """
        if username is not None:
            collectible = raw.types.InputCollectibleUsername(username=username.lstrip("@"))
        elif phone_number is not None:
            collectible = raw.types.InputCollectiblePhone(phone=phone_number)
        else:
            raise ValueError("Pass username or phone_number")

        r = await self.invoke(raw.functions.fragment.GetCollectibleInfo(collectible=collectible))

        return types.CollectibleInfo._parse(self, r)

    async def assign_collectible_username(
        self: "pyrogram.Client",
        username: str,
        chat_id: Union[int, str] = None
    ) -> "types.CollectibleAssignment":
        """Assign a collectible username you own on Fragment.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            username (``str``):
                The collectible username, without "@".

            chat_id (``int`` | ``str``, *optional*):
                Bot or chat to assign the username to. Omit it to assign the username to your account.

        Returns:
            :obj:`~pyrogram.types.CollectibleAssignment`: Whether the username was assigned,
            or the TON transfer that completes the assignment.

        Example:
            .. code-block:: python

                r = await app.assign_collectible_username("mybot", "mybot_bot")
                if not r.is_assigned:
                    print(r.nft_address, r.amount)
        """
        r = await self.invoke(
            raw.functions.fragment.AssignUsername(
                username=username.lstrip("@"),
                peer=await self.resolve_peer(chat_id) if chat_id is not None else None
            )
        )

        return types.CollectibleAssignment._parse(r)
