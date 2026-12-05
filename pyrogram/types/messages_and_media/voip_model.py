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
from ..object import Object


class VoipModel(Object):
    """A model used for calls.

    Parameters:
        document (:obj:`~pyrogram.types.Document`):
            Model file.

        version (``int``):
            Version of the model.
    """

    def __init__(
        self, *,
        document: "types.Document",
        version: int
    ):
        super().__init__()

        self.document = document
        self.version = version

    @staticmethod
    def _parse(client: "pyrogram.Client", model: "raw.types.VoipModel") -> "VoipModel":
        file_name = next(
            (a.file_name for a in model.document.attributes if isinstance(a, raw.types.DocumentAttributeFilename)),
            None
        )
        document = types.Document._parse(client, model.document, file_name)

        return VoipModel(document=document, version=model.version)
