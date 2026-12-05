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


class CallModels:
    async def get_voip_models(
        self: "pyrogram.Client",
        version: int = 0
    ) -> List["types.VoipModel"]:
        """Get the models used for calls.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            version (``int``, *optional*):
                Version of the models you already have.

        Returns:
            List of :obj:`~pyrogram.types.VoipModel`: The models.

        Example:
            .. code-block:: python

                for model in await app.get_voip_models():
                    print(model.version)
        """
        r = await self.invoke(raw.functions.messages.GetVoipModels(version=version))

        return types.List(types.VoipModel._parse(self, m) for m in r)

    async def get_transcription_models(
        self: "pyrogram.Client",
        version: int = 0
    ) -> List["types.TranscriptionModel"]:
        """Get the models used for transcriptions.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            version (``int``, *optional*):
                Version of the models you already have.

        Returns:
            List of :obj:`~pyrogram.types.TranscriptionModel`: The models.

        Example:
            .. code-block:: python

                for model in await app.get_transcription_models():
                    print(model.languages)
        """
        r = await self.invoke(raw.functions.messages.GetTranscriptionModels(version=version))

        return types.List(types.TranscriptionModel._parse(self, m) for m in r)
