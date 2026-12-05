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
from pyrogram import enums, raw, types, utils
from .rich_messages import _rich


async def _input_user(client: "pyrogram.Client", user_id: Optional[Union[int, str]]):
    if user_id is None:
        return raw.types.InputUserEmpty()

    peer = await client.resolve_peer(user_id)

    return raw.types.InputUser(user_id=peer.user_id, access_hash=peer.access_hash)


async def _peer_entities(client: "pyrogram.Client", peer):
    # welcome messages come without chats and users: fetch the chat they belong to
    if isinstance(peer, raw.types.InputPeerChannel):
        r = await client.invoke(raw.functions.channels.GetChannels(
            id=[raw.types.InputChannel(channel_id=peer.channel_id, access_hash=peer.access_hash)]))
        return {}, {i.id: i for i in r.chats}

    if isinstance(peer, raw.types.InputPeerChat):
        r = await client.invoke(raw.functions.messages.GetChats(id=[peer.chat_id]))
        return {}, {i.id: i for i in r.chats}

    r = await client.invoke(raw.functions.users.GetUsers(
        id=[raw.types.InputUser(user_id=peer.user_id, access_hash=peer.access_hash)]))
    return {i.id: i for i in r}, {}


async def _first_ephemeral(client, r):
    users = {i.id: i for i in r.users}
    chats = {i.id: i for i in r.chats}

    for i in r.updates:
        if isinstance(i, (raw.types.UpdateNewEphemeralMessage, raw.types.UpdateEditEphemeralMessage)):
            return await types.EphemeralMessage._parse(client, i.message, users, chats)


class EphemeralMessages:
    async def send_ephemeral_message(
        self: "pyrogram.Client",
        chat_id: Union[int, str],
        text: str,
        receiver_user_id: Union[int, str] = None,
        callback_query_id: int = None,
        reply_to_ephemeral_message_id: int = None,
        parse_mode: Optional["enums.ParseMode"] = None,
        entities: List["types.MessageEntity"] = None,
        rich: bool = False,
        show_above_text: bool = None,
        welcome: bool = None,
        anchor: bool = None,
        protect_content: bool = None,
        reply_markup: Union[
            "types.InlineKeyboardMarkup",
            "types.ReplyKeyboardMarkup",
            "types.ReplyKeyboardRemove",
            "types.ForceReply"
        ] = None
    ) -> Optional["types.EphemeralMessage"]:
        """Send a message visible only to one member of a chat.

        Pass *callback_query_id* or *reply_to_ephemeral_message_id* to answer an action of the user
        within 15 seconds. Chat administrators can message any member without them.

        .. include:: /_includes/usable-by/bots.rst

        Parameters:
            chat_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the target chat.

            text (``str``):
                Text of the message. With *rich* it is the HTML or Markdown of a rich message.

            receiver_user_id (``int`` | ``str``, *optional*):
                The user who sees the message. Omit it to answer a callback query.

            callback_query_id (``int``, *optional*):
                Identifier of the callback query to answer.

            reply_to_ephemeral_message_id (``int``, *optional*):
                Identifier of the ephemeral message to reply to.

            parse_mode (:obj:`~pyrogram.enums.ParseMode`, *optional*):
                Parse mode of *text*. With *rich* it must be HTML (default) or Markdown.

            entities (List of :obj:`~pyrogram.types.MessageEntity`, *optional*):
                Special entities in the text, instead of *parse_mode*.

            rich (``bool``, *optional*):
                Pass True to send *text* as a rich message.

            show_above_text (``bool``, *optional*):
                Pass True to show the media above the text.

            welcome (``bool``, *optional*):
                Pass True to make it a welcome message.

            anchor (``bool``, *optional*):
                Pass True to anchor the message to the one it replies to.

            protect_content (``bool``, *optional*):
                Protects the contents of the message from forwarding and saving.

            reply_markup (:obj:`~pyrogram.types.InlineKeyboardMarkup` | :obj:`~pyrogram.types.ReplyKeyboardMarkup` | :obj:`~pyrogram.types.ReplyKeyboardRemove` | :obj:`~pyrogram.types.ForceReply`, *optional*):
                Additional interface options.

        Returns:
            :obj:`~pyrogram.types.EphemeralMessage`: The sent message, or None if Telegram returned none.

        Example:
            .. code-block:: python

                await app.send_ephemeral_message(chat_id, "Only you see this", receiver_user_id=user_id)
        """
        if rich:
            message, ents, rich_message = "", None, _rich(text, parse_mode or enums.ParseMode.HTML, None, None)
        else:
            message, ents = (await utils.parse_text_entities(self, text, parse_mode, entities)).values()
            rich_message = None

        r = await self.invoke(
            raw.functions.ephemeral.SendMessage(
                peer=await self.resolve_peer(chat_id),
                receiver_id=await _input_user(self, receiver_user_id),
                query_id=callback_query_id,
                message=message,
                entities=ents or None,
                rich_message=rich_message,
                random_id=self.rnd_id(),
                reply_to=raw.types.InputReplyToEphemeralMessage(id=reply_to_ephemeral_message_id)
                if reply_to_ephemeral_message_id else None,
                invert_media=show_above_text,
                welcome=welcome,
                anchor=anchor,
                noforwards=protect_content,
                reply_markup=await reply_markup.write(self) if reply_markup else None
            )
        )

        return await _first_ephemeral(self, r)

    async def edit_ephemeral_message(
        self: "pyrogram.Client",
        chat_id: Union[int, str],
        receiver_user_id: Union[int, str],
        message_id: int,
        text: str,
        parse_mode: Optional["enums.ParseMode"] = None,
        entities: List["types.MessageEntity"] = None,
        rich: bool = False,
        show_above_text: bool = None,
        welcome: bool = None,
        reply_markup: "types.InlineKeyboardMarkup" = None
    ) -> Optional["types.EphemeralMessage"]:
        """Edit the text or the rich message of an ephemeral message.

        .. include:: /_includes/usable-by/bots.rst

        Parameters:
            chat_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the target chat.

            receiver_user_id (``int`` | ``str``):
                The user who sees the message.

            message_id (``int``):
                Identifier of the ephemeral message.

            text (``str``):
                New text. With *rich* it is the HTML or Markdown of a rich message.

            parse_mode (:obj:`~pyrogram.enums.ParseMode`, *optional*):
                Parse mode of *text*. With *rich* it must be HTML (default) or Markdown.

            entities (List of :obj:`~pyrogram.types.MessageEntity`, *optional*):
                Special entities in the text, instead of *parse_mode*.

            rich (``bool``, *optional*):
                Pass True to send *text* as a rich message.

            show_above_text (``bool``, *optional*):
                Pass True to show the media above the text.

            welcome (``bool``, *optional*):
                Pass True if it is a welcome message.

            reply_markup (:obj:`~pyrogram.types.InlineKeyboardMarkup`, *optional*):
                New inline keyboard.

        Returns:
            :obj:`~pyrogram.types.EphemeralMessage`: The edited message, or None if Telegram returned none.

        Example:
            .. code-block:: python

                await app.edit_ephemeral_message(chat_id, user_id, message_id, "New text")
        """
        if rich:
            message, ents, rich_message = None, None, _rich(text, parse_mode or enums.ParseMode.HTML, None, None)
        else:
            message, ents = (await utils.parse_text_entities(self, text, parse_mode, entities)).values()
            rich_message = None

        r = await self.invoke(
            raw.functions.ephemeral.EditMessage(
                peer=await self.resolve_peer(chat_id),
                receiver_id=await _input_user(self, receiver_user_id),
                id=message_id,
                message=message,
                entities=ents or None,
                rich_message=rich_message,
                invert_media=show_above_text,
                welcome=welcome,
                reply_markup=await reply_markup.write(self) if reply_markup else None
            )
        )

        return await _first_ephemeral(self, r)

    async def delete_ephemeral_message(
        self: "pyrogram.Client",
        chat_id: Union[int, str],
        receiver_user_id: Union[int, str],
        message_id: int
    ) -> bool:
        """Delete an ephemeral message.

        .. include:: /_includes/usable-by/bots.rst

        Parameters:
            chat_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the target chat.

            receiver_user_id (``int`` | ``str``):
                The user who sees the message.

            message_id (``int``):
                Identifier of the ephemeral message.

        Returns:
            ``bool``: True on success.

        Example:
            .. code-block:: python

                await app.delete_ephemeral_message(chat_id, user_id, message_id)
        """
        return await self.invoke(
            raw.functions.ephemeral.DeleteMessage(
                peer=await self.resolve_peer(chat_id),
                receiver_id=await _input_user(self, receiver_user_id),
                id=message_id
            )
        )

    async def get_welcome_messages(
        self: "pyrogram.Client",
        chat_id: Union[int, str]
    ) -> List["types.EphemeralMessage"]:
        """Get the welcome messages of a chat.

        .. include:: /_includes/usable-by/bots.rst

        Parameters:
            chat_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the target chat.

        Returns:
            List of :obj:`~pyrogram.types.EphemeralMessage`: The welcome messages.

        Example:
            .. code-block:: python

                messages = await app.get_welcome_messages(chat_id)
        """
        peer = await self.resolve_peer(chat_id)

        r = await self.invoke(raw.functions.ephemeral.GetWelcomeMessages(peer=peer, hash=0))

        if isinstance(r, raw.types.ephemeral.WelcomeMessagesNotModified):
            return []

        users, chats = await _peer_entities(self, peer)

        return [await types.EphemeralMessage._parse(self, m, users, chats) for m in r.messages]

    async def delete_welcome_message(
        self: "pyrogram.Client",
        chat_id: Union[int, str],
        message_id: Optional[int] = None
    ) -> bool:
        """Delete one welcome message of a chat, or all of them.

        .. include:: /_includes/usable-by/bots.rst

        Parameters:
            chat_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the target chat.

            message_id (``int``, *optional*):
                Identifier of the welcome message. Omit it to delete all of them.

        Returns:
            ``bool``: True on success.

        Example:
            .. code-block:: python

                await app.delete_welcome_message(chat_id)
        """
        peer = await self.resolve_peer(chat_id)

        if message_id is None:
            return await self.invoke(raw.functions.ephemeral.DeleteAllWelcomeMessages(peer=peer))

        return await self.invoke(raw.functions.ephemeral.DeleteWelcomeMessage(peer=peer, id=message_id))
