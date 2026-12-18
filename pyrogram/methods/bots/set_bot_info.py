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
import io
import os
from typing import BinaryIO, Union

import pyrogram
from pyrogram import raw, utils
from pyrogram.file_id import FileType


class SetBotInfo:
    async def set_bot_info(
        self: "pyrogram.Client",
        bot_id: Union[int, str] = None,
        language_code: str = "",
        name: str = None,
        about: str = None,
        description: str = None,
        description_photo: Union[str, BinaryIO] = None,
        description_animation: Union[str, BinaryIO] = None
    ) -> bool:
        """Change the name, the short description or the description of a bot.

        .. include:: /_includes/usable-by/users-bots.rst

        Parameters:
            bot_id (``int`` | ``str``, *optional*):
                The bot to change, if you own it. Omit it when the bot changes itself.

            language_code (``str``, *optional*):
                Two-letter language code the texts are for. Empty for all languages without their own texts.

            name (``str``, *optional*):
                New name of the bot.

            about (``str``, *optional*):
                New short description, shown in the bot profile.

            description (``str``, *optional*):
                New description, shown in the empty chat with the bot.

            description_photo (``str`` | ``BinaryIO``, *optional*):
                Photo shown above the description: a file path, a file-like object or a file_id.

            description_animation (``str`` | ``BinaryIO``, *optional*):
                Video or GIF shown above the description: a file path, a file-like object or a file_id.

        Returns:
            ``bool``: True on success.

        Example:
            .. code-block:: python

                await app.set_bot_info(description="Hello!", description_photo="cover.jpg")
        """
        bot = await self.resolve_peer(bot_id) if bot_id is not None else None
        peer = bot or raw.types.InputPeerSelf()

        photo = None
        if description_photo is not None:
            if isinstance(description_photo, io.IOBase) or os.path.isfile(description_photo):
                r = await self.invoke(
                    raw.functions.messages.UploadMedia(
                        peer=peer,
                        media=raw.types.InputMediaUploadedPhoto(file=await self.save_file(description_photo))
                    )
                )
                photo = raw.types.InputPhoto(
                    id=r.photo.id,
                    access_hash=r.photo.access_hash,
                    file_reference=r.photo.file_reference
                )
            else:
                photo = utils.get_input_media_from_file_id(description_photo, FileType.PHOTO).id

        document = None
        if description_animation is not None:
            if isinstance(description_animation, io.IOBase) or os.path.isfile(description_animation):
                r = await self.invoke(
                    raw.functions.messages.UploadMedia(
                        peer=peer,
                        media=raw.types.InputMediaUploadedDocument(
                            mime_type=self.guess_mime_type(getattr(description_animation, "name", description_animation))
                            or "video/mp4",
                            file=await self.save_file(description_animation),
                            attributes=[raw.types.DocumentAttributeAnimated()]
                        )
                    )
                )
                document = raw.types.InputDocument(
                    id=r.document.id,
                    access_hash=r.document.access_hash,
                    file_reference=r.document.file_reference
                )
            else:
                document = utils.get_input_media_from_file_id(description_animation).id

        return await self.invoke(
            raw.functions.bots.SetBotInfo(
                bot=bot,
                lang_code=language_code,
                name=name,
                about=about,
                description=description,
                description_photo=photo,
                description_document=document
            )
        )
