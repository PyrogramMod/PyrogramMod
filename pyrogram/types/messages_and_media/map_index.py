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

from typing import Optional

import pyrogram
from pyrogram import raw, types
from ..object import Object


class MapIndex(Object):
    """Fixed files of an offline vector map release used by the official apps.

    Parameters:
        version (``int``):
            Version of the release.

        index (:obj:`~pyrogram.types.Document`, *optional*):
            ``index.bin``: the roots of the tile packs of the release.

        style (:obj:`~pyrogram.types.Document`, *optional*):
            ``style.zip``: the MapLibre styles ``style.json`` (light) and ``style-dark.json``.

        glyphs (:obj:`~pyrogram.types.Document`, *optional*):
            ``glyphs.zip``: font glyphs of the map labels, one PBF file per font and range.
    """

    def __init__(
        self, *,
        client: "pyrogram.Client" = None,
        version: int,
        index: Optional["types.Document"] = None,
        style: Optional["types.Document"] = None,
        glyphs: Optional["types.Document"] = None
    ):
        super().__init__(client)

        self.version = version
        self.index = index
        self.style = style
        self.glyphs = glyphs

    @staticmethod
    def _document(client: "pyrogram.Client", doc) -> Optional["types.Document"]:
        if not isinstance(doc, raw.types.Document):
            return None

        file_name = next(
            (a.file_name for a in doc.attributes if isinstance(a, raw.types.DocumentAttributeFilename)), None
        )
        return types.Document._parse(client, doc, file_name)

    @staticmethod
    def _parse(client: "pyrogram.Client", map_index: "raw.types.MapIndex", version: int) -> "MapIndex":
        return MapIndex(
            client=client,
            version=version,
            index=MapIndex._document(client, map_index.index),
            style=MapIndex._document(client, map_index.style),
            glyphs=MapIndex._document(client, map_index.glyphs)
        )
