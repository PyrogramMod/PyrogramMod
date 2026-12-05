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

from typing import List, Union

import pyrogram
from pyrogram import raw, types


class GetUserProfileAudios:
    async def get_user_profile_audios(
        self: "pyrogram.Client",
        user_id: Union[int, str],
        offset: int = 0,
        limit: int = 100
    ) -> List["types.Audio"]:
        """Get the audios added to the profile of a user.

        .. include:: /_includes/usable-by/users-bots.rst

        Parameters:
            user_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the target user.

            offset (``int``, *optional*):
                Number of audios to skip.

            limit (``int``, *optional*):
                Maximum number of audios to return.

        Returns:
            List of :obj:`~pyrogram.types.Audio`: The audios.

        Example:
            .. code-block:: python

                for audio in await app.get_user_profile_audios("me"):
                    print(audio.title)
        """
        r = await self.invoke(
            raw.functions.users.GetSavedMusic(
                id=await self.resolve_peer(user_id),
                offset=offset,
                limit=limit,
                hash=0
            )
        )

        audios = types.List()

        for document in getattr(r, "documents", []):
            attributes = {type(a): a for a in document.attributes}
            audio_attributes = attributes.get(raw.types.DocumentAttributeAudio)

            if audio_attributes is None:
                continue

            file_name = getattr(attributes.get(raw.types.DocumentAttributeFilename), "file_name", None)
            audios.append(types.Audio._parse(self, document, audio_attributes, file_name))

        return audios
