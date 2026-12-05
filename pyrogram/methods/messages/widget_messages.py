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

from typing import List, Optional, Union

import pyrogram
from pyrogram import raw, types


class WidgetMessages:
    async def get_widget_public_data(
        self: "pyrogram.Client",
        chat_id: Union[int, str],
        message_id: int,
        hash: int = 0
    ) -> Optional["types.WidgetPublicData"]:
        """Get the shared state of the widget of a message.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            chat_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the target chat.

            message_id (``int``):
                Identifier of the widget message.

            hash (``int``, *optional*):
                Hash of the state you already have; None is returned if it is unchanged.

        Returns:
            :obj:`~pyrogram.types.WidgetPublicData`: The state, or None if it is not modified.

        Example:
            .. code-block:: python

                data = await app.get_widget_public_data(chat_id, message_id)
                print(data.data)
        """
        r = await self.invoke(
            raw.functions.messages.GetWidgetPublicData(
                peer=await self.resolve_peer(chat_id),
                msg_id=message_id,
                hash=hash
            )
        )

        if isinstance(r, raw.types.messages.WidgetPublicDataNotModified):
            return None

        return types.WidgetPublicData._parse(r)

    async def get_bot_widget_query_answer(
        self: "pyrogram.Client",
        chat_id: Union[int, str],
        message_id: int,
        data: Union[str, bytes],
        with_wallet: bool = None
    ) -> Optional[str]:
        """Send a query to the widget of a message and wait for the bot's answer.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            chat_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the target chat.

            message_id (``int``):
                Identifier of the widget message.

            data (``str`` | ``bytes``):
                Data sent to the bot (1-64 bytes).

            with_wallet (``bool``, *optional*):
                Pass True to let the widget use the wallet of the user.

        Returns:
            ``str``: The answer of the bot, or None if it answered nothing.

        Example:
            .. code-block:: python

                answer = await app.get_bot_widget_query_answer(chat_id, message_id, "ping")
        """
        r = await self.invoke(
            raw.functions.messages.GetBotWidgetQueryAnswer(
                peer=await self.resolve_peer(chat_id),
                msg_id=message_id,
                query_type=raw.types.WidgetQueryTypeData(with_wallet=with_wallet),
                data=data.encode() if isinstance(data, str) else data
            )
        )

        return r.result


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
