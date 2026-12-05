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

from typing import List

import pyrogram
from pyrogram import raw, types


class WalletMisc:
    async def get_wallet_backup_holder_dcs(
        self: "pyrogram.Client"
    ) -> List["types.WalletHolderDc"]:
        """Get the datacenters that hold backups of the wallet.

        .. include:: /_includes/usable-by/users.rst

        Returns:
            List of :obj:`~pyrogram.types.WalletHolderDc`: The datacenters.

        Example:
            .. code-block:: python

                for dc in await app.get_wallet_backup_holder_dcs():
                    print(dc.dc)
        """
        r = await self.invoke(raw.functions.wallet.GetBackupHolderDcs())

        return types.List(types.WalletHolderDc._parse(h) for h in r)

    async def get_ton_connect_next_event_id(
        self: "pyrogram.Client",
        session_id: int
    ) -> int:
        """Get the identifier of the next event of a TON Connect session.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            session_id (``int``):
                Identifier of the session.

        Returns:
            ``int``: The event identifier.

        Example:
            .. code-block:: python

                event_id = await app.get_ton_connect_next_event_id(session_id)
        """
        r = await self.invoke(raw.functions.wallet.TonConnectNextEventId(session_id=session_id))

        return r.event_id
