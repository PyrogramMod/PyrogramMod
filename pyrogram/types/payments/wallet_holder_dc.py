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


class WalletHolderDc(Object):
    """A datacenter that holds backups of the wallet.

    Parameters:
        dc (``int``):
            Identifier of the datacenter.

        public_key (``bytes``):
            Public key of the datacenter.
    """

    def __init__(
        self, *,
        dc: int,
        public_key: bytes
    ):
        super().__init__()

        self.dc = dc
        self.public_key = public_key

    @staticmethod
    def _parse(holder: "raw.types.wallet.HolderDc") -> "WalletHolderDc":
        return WalletHolderDc(dc=holder.dc, public_key=holder.public_key)
