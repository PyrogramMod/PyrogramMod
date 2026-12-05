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

from pyrogram import raw
from ..object import Object


class StatsGraph(Object):
    """A graph of statistics.

    Parameters:
        json (``str``, *optional*):
            JSON data of the graph.

        zoom_token (``str``, *optional*):
            Token to ask for a zoomed version of the graph.

        token (``str``, *optional*):
            Token to ask for the graph, when it is not ready yet.

        error (``str``, *optional*):
            Why the graph is not available.
    """

    def __init__(
        self, *,
        json: Optional[str] = None,
        zoom_token: Optional[str] = None,
        token: Optional[str] = None,
        error: Optional[str] = None
    ):
        super().__init__()

        self.json = json
        self.zoom_token = zoom_token
        self.token = token
        self.error = error

    @staticmethod
    def _parse(graph: "raw.base.StatsGraph") -> "StatsGraph":
        if isinstance(graph, raw.types.StatsGraph):
            return StatsGraph(json=graph.json.data, zoom_token=graph.zoom_token)

        if isinstance(graph, raw.types.StatsGraphAsync):
            return StatsGraph(token=graph.token)

        return StatsGraph(error=graph.error)
