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

from pyrogram import raw
from ..object import Object


class OnrampProvider(Object):
    """A provider to buy crypto currency.

    Parameters:
        id (``str``):
            Identifier of the provider.

        name (``str``):
            Name of the provider.

        crypto_currencies (List of ``str``):
            Crypto currencies the provider sells.

        supports_base_currencies (``bool``):
            The provider can list its base currencies.

        supports_limits (``bool``):
            The provider can give limits.

        supports_quote (``bool``):
            The provider can give quotes.
    """

    def __init__(
        self, *,
        id: str,
        name: str,
        crypto_currencies: List[str],
        supports_base_currencies: bool,
        supports_limits: bool,
        supports_quote: bool
    ):
        super().__init__()

        self.id = id
        self.name = name
        self.crypto_currencies = crypto_currencies
        self.supports_base_currencies = supports_base_currencies
        self.supports_limits = supports_limits
        self.supports_quote = supports_quote

    @staticmethod
    def _parse(provider: "raw.types.OnrampProviderInfo") -> "OnrampProvider":
        return OnrampProvider(
            id=provider.id,
            name=provider.name,
            crypto_currencies=provider.crypto_currencies,
            supports_base_currencies=bool(provider.supports_base_currencies),
            supports_limits=bool(provider.supports_limits),
            supports_quote=bool(provider.supports_quote)
        )
