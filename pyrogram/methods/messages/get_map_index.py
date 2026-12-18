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


async def _map_version(client: "pyrogram.Client") -> int:
    config = await client.invoke(raw.functions.help.GetAppConfig(hash=0))
    values = getattr(getattr(config, "config", None), "value", None) or []
    version = next(
        (int(v.value.value) for v in values
         if v.key == "map_version" and isinstance(v.value, raw.types.JsonNumber)),
        0
    )

    if not version:
        raise ValueError("The app config has no map_version: pass version explicitly")

    return version


class Maps:
    async def get_map_index(
        self: "pyrogram.Client",
        version: int = None
    ) -> "types.MapIndex":
        """Get the files of the offline vector map release used by the official apps.

        The release is built from OpenStreetMap data. Its tiles are split into packs, which are not part of the index.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            version (``int``, *optional*):
                Release to read. Defaults to ``map_version`` from the app config.
                A release never changes: a new build has a new version.

        Returns:
            :obj:`~pyrogram.types.MapIndex`: The map files. Download them with :meth:`~pyrogram.Client.download_media`.

        Raises:
            ValueError: If *version* is omitted and the app config has no ``map_version``.

        Example:
            .. code-block:: python

                map_index = await app.get_map_index()
                await app.download_media(map_index.style)
        """
        if version is None:
            version = await _map_version(self)

        r = await self.invoke(raw.functions.messages.GetMapIndex(version=version))

        return types.MapIndex._parse(self, r, version)

    async def get_map_packs(
        self: "pyrogram.Client",
        roots: List[int],
        version: int = None
    ) -> List["types.Document"]:
        """Get the tile packs of an offline vector map release.

        A pack is a PMTiles v3 archive of vector tiles, named by its root. The roots of a release are listed in
        ``index.bin`` of :meth:`~pyrogram.Client.get_map_index`. Download only the byte ranges you need.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            roots (List of ``int``):
                Roots of the packs to get. They are requested 32 at a time.

            version (``int``, *optional*):
                Release to read. Defaults to ``map_version`` from the app config.

        Returns:
            List of :obj:`~pyrogram.types.Document`: The packs, in the order of *roots*.

        Example:
            .. code-block:: python

                packs = await app.get_map_packs([0, 1])
                for pack in packs:
                    await app.download_media(pack)
        """
        if version is None:
            version = await _map_version(self)

        packs = types.List()

        for i in range(0, len(roots), 32):
            r = await self.invoke(raw.functions.messages.GetMapPacks(version=version, roots=roots[i:i + 32]))
            packs.extend(types.MapIndex._document(self, d) for d in r)

        return packs
