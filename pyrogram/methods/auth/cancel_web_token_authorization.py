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

import pyrogram
from pyrogram import raw


class CancelWebTokenAuthorization:
    async def cancel_web_token_authorization(
        self: "pyrogram.Client",
        web_auth_token: str
    ) -> bool:
        """Cancel a pending login made with a web token.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            web_auth_token (``str``):
                The token of the login to cancel.

        Returns:
            ``bool``: True on success.

        Example:
            .. code-block:: python

                await app.cancel_web_token_authorization(token)
        """
        return await self.invoke(
            raw.functions.auth.CancelWebTokenAuthorization(web_auth_token=web_auth_token)
        )
