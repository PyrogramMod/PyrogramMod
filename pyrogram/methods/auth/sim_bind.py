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

from typing import Optional

import pyrogram
from pyrogram import raw, types


class SimBind:
    async def get_sim_bind_state(
        self: "pyrogram.Client"
    ) -> Optional["types.SimBindState"]:
        """Get the SIM binding state of the account.

        .. include:: /_includes/usable-by/users.rst

        Returns:
            :obj:`~pyrogram.types.SimBindState`: The state, or None if Telegram did not send it.

        Example:
            .. code-block:: python

                state = await app.get_sim_bind_state()
                print(state.is_bound)
        """
        r = await self.invoke(raw.functions.account.GetSimBindState())

        for update in getattr(r, "updates", []):
            if isinstance(update, raw.types.UpdateSimBindState):
                return types.SimBindState._parse(update.state)

    async def request_sim_bind(
        self: "pyrogram.Client"
    ) -> "types.SentCode":
        """Request the code to bind a SIM card to the account.

        .. include:: /_includes/usable-by/users.rst

        Returns:
            :obj:`~pyrogram.types.SentCode`: The sent code. Use its ``phone_code_hash`` with
            :meth:`~pyrogram.Client.confirm_sim_bind`.

        Example:
            .. code-block:: python

                sent = await app.request_sim_bind()
                await app.confirm_sim_bind(sent.phone_code_hash, "12345")
        """
        r = await self.invoke(raw.functions.account.RequestSimBind(settings=raw.types.CodeSettings()))

        return types.SentCode._parse(r)

    async def confirm_sim_bind(
        self: "pyrogram.Client",
        phone_code_hash: str,
        phone_code: str
    ) -> bool:
        """Confirm the SIM binding with the received code.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            phone_code_hash (``str``):
                Hash of the sent code.

            phone_code (``str``):
                The code you received.

        Returns:
            ``bool``: True on success.
        """
        await self.invoke(
            raw.functions.account.ConfirmSimBind(phone_code_hash=phone_code_hash, phone_code=phone_code)
        )

        return True

    async def request_sim_bind_outbound(
        self: "pyrogram.Client"
    ) -> "types.SimBindChallenge":
        """Request a challenge to bind a SIM card by sending a message from it.

        .. include:: /_includes/usable-by/users.rst

        Returns:
            :obj:`~pyrogram.types.SimBindChallenge`: The challenge.
        """
        r = await self.invoke(raw.functions.account.RequestSimBindOutbound())

        return types.SimBindChallenge._parse(r)

    async def confirm_sim_bind_outbound(
        self: "pyrogram.Client",
        token: str
    ) -> bool:
        """Confirm the outbound SIM binding.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            token (``str``):
                Token of :obj:`~pyrogram.types.SimBindChallenge`.

        Returns:
            ``bool``: True on success.
        """
        await self.invoke(raw.functions.account.ConfirmSimBindOutbound(token=token))

        return True

    async def report_sim_state(
        self: "pyrogram.Client",
        sim_present: bool = None,
        sim_changed: bool = None
    ) -> bool:
        """Report the current SIM card state of the device.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            sim_present (``bool``, *optional*):
                A SIM card is present.

            sim_changed (``bool``, *optional*):
                The SIM card changed.

        Returns:
            ``bool``: True on success.
        """
        await self.invoke(
            raw.functions.account.ReportSimState(sim_present=sim_present, sim_changed=sim_changed)
        )

        return True
