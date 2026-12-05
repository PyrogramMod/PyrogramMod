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

from pyrogram import raw
from ..object import Object


class WidgetPublicData(Object):
    """Shared state of the widget on a bot's profile.

    Parameters:
        data (``str``):
            The state.

        period (``int``):
            Seconds after which the state should be requested again.

        hash (``int``):
            Hash of the state, pass it to :meth:`~pyrogram.Client.get_profile_widget_public_data`
            to know whether the state changed.
    """

    def __init__(self, *, data: str, period: int, hash: int):
        super().__init__()

        self.data = data
        self.period = period
        self.hash = hash

    @staticmethod
    def _parse(data: raw.types.messages.WidgetPublicData) -> "WidgetPublicData":
        return WidgetPublicData(data=data.data, period=data.period, hash=data.hash)
