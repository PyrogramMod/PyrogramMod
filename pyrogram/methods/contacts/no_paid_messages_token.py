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


class NoPaidMessagesToken:
    async def export_no_paid_messages_token(
        self: "pyrogram.Client",
        revoke: bool = None,
        temporary: bool = None
    ) -> "types.NoPaidMessagesToken":
        """Create a token that lets its holder write to you without paying.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            revoke (``bool``, *optional*):
                Pass True to revoke the previous tokens.

            temporary (``bool``, *optional*):
                Pass True to get a token that expires.

        Returns:
            :obj:`~pyrogram.types.NoPaidMessagesToken`: The token.

        Example:
            .. code-block:: python

                t = await app.export_no_paid_messages_token()
                print(t.url)
        """
        r = await self.invoke(
            raw.functions.contacts.ExportNoPaidMessagesToken(revoke=revoke, temporary=temporary)
        )

        return types.NoPaidMessagesToken._parse(r)

    async def import_no_paid_messages_token(
        self: "pyrogram.Client",
        user_id: Union[int, str],
        token: str
    ) -> "types.User":
        """Use a token to write to a user without paying.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            user_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the user who gave the token.

            token (``str``):
                The token.

        Returns:
            :obj:`~pyrogram.types.User`: The user.

        Example:
            .. code-block:: python

                await app.import_no_paid_messages_token(user_id, token)
        """
        r = await self.invoke(
            raw.functions.contacts.ImportNoPaidMessagesToken(
                user_id=await self.resolve_peer(user_id),
                token=token
            )
        )

        return types.User._parse(self, r)
