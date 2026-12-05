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

from datetime import datetime
from typing import Optional, Union

import pyrogram
from pyrogram import enums, raw, types, utils


def _rich(text: str, parse_mode: "enums.ParseMode", rtl: Optional[bool], no_auto_link: Optional[bool]):
    if parse_mode == enums.ParseMode.HTML:
        return raw.types.InputRichMessageHTML(html=text, rtl=rtl, noautolink=no_auto_link)

    if parse_mode == enums.ParseMode.MARKDOWN:
        return raw.types.InputRichMessageMarkdown(markdown=text, rtl=rtl, noautolink=no_auto_link)

    raise ValueError("parse_mode must be ParseMode.HTML or ParseMode.MARKDOWN")


class RichMessages:
    async def send_rich_message(
        self: "pyrogram.Client",
        chat_id: Union[int, str],
        text: str,
        parse_mode: "enums.ParseMode" = enums.ParseMode.HTML,
        rtl: bool = None,
        no_auto_link: bool = None,
        disable_notification: bool = None,
        reply_to_message_id: int = None,
        message_thread_id: int = None,
        schedule_date: datetime = None,
        protect_content: bool = None,
        message_effect_id: int = None,
        reply_markup: Union[
            "types.InlineKeyboardMarkup",
            "types.ReplyKeyboardMarkup",
            "types.ReplyKeyboardRemove",
            "types.ForceReply"
        ] = None
    ) -> "types.Message":
        """Send a rich message.

        A rich message is a document with titles, lists, quotes and other blocks. Telegram turns
        the HTML or Markdown *text* into the blocks.

        .. include:: /_includes/usable-by/users-bots.rst

        Parameters:
            chat_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the target chat.

            text (``str``):
                Text of the message, written in HTML or Markdown.

            parse_mode (:obj:`~pyrogram.enums.ParseMode`, *optional*):
                :obj:`~pyrogram.enums.ParseMode.HTML` (default) or :obj:`~pyrogram.enums.ParseMode.MARKDOWN`.

            rtl (``bool``, *optional*):
                Pass True if the text is written right to left.

            no_auto_link (``bool``, *optional*):
                Pass True to not turn URLs into links automatically.

            disable_notification (``bool``, *optional*):
                Sends the message silently.

            reply_to_message_id (``int``, *optional*):
                If the message is a reply, ID of the original message.

            message_thread_id (``int``, *optional*):
                Unique identifier of a message thread to which the message belongs.

            schedule_date (:py:obj:`~datetime.datetime`, *optional*):
                Date when the message will be automatically sent.

            protect_content (``bool``, *optional*):
                Protects the contents of the sent message from forwarding and saving.

            message_effect_id (``int``, *optional*):
                Unique identifier of the message effect to add to the message.

            reply_markup (:obj:`~pyrogram.types.InlineKeyboardMarkup` | :obj:`~pyrogram.types.ReplyKeyboardMarkup` | :obj:`~pyrogram.types.ReplyKeyboardRemove` | :obj:`~pyrogram.types.ForceReply`, *optional*):
                Additional interface options.

        Returns:
            :obj:`~pyrogram.types.Message`: On success, the sent message is returned.

        Example:
            .. code-block:: python

                await app.send_rich_message(chat_id, "<h1>Title</h1><p>Some <b>text</b></p>")
        """
        r = await self.invoke(
            raw.functions.messages.SendMessage(
                peer=await self.resolve_peer(chat_id),
                message="",
                random_id=self.rnd_id(),
                rich_message=_rich(text, parse_mode, rtl, no_auto_link),
                silent=disable_notification or None,
                reply_to=utils.get_reply_head_fm(message_thread_id, reply_to_message_id),
                schedule_date=utils.datetime_to_timestamp(schedule_date),
                noforwards=protect_content,
                effect=message_effect_id,
                reply_markup=await reply_markup.write(self) if reply_markup else None
            )
        )

        for i in r.updates:
            if isinstance(i, (raw.types.UpdateNewMessage, raw.types.UpdateNewChannelMessage,
                              raw.types.UpdateNewScheduledMessage)):
                return await types.Message._parse(
                    self, i.message,
                    {i.id: i for i in r.users},
                    {i.id: i for i in r.chats}
                )

    async def edit_rich_message(
        self: "pyrogram.Client",
        chat_id: Union[int, str],
        message_id: int,
        text: str,
        parse_mode: "enums.ParseMode" = enums.ParseMode.HTML,
        rtl: bool = None,
        no_auto_link: bool = None,
        reply_markup: "types.InlineKeyboardMarkup" = None
    ) -> "types.Message":
        """Edit a rich message.

        .. include:: /_includes/usable-by/users-bots.rst

        Parameters:
            chat_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the target chat.

            message_id (``int``):
                Identifier of the message to edit.

            text (``str``):
                New text of the message, written in HTML or Markdown.

            parse_mode (:obj:`~pyrogram.enums.ParseMode`, *optional*):
                :obj:`~pyrogram.enums.ParseMode.HTML` (default) or :obj:`~pyrogram.enums.ParseMode.MARKDOWN`.

            rtl (``bool``, *optional*):
                Pass True if the text is written right to left.

            no_auto_link (``bool``, *optional*):
                Pass True to not turn URLs into links automatically.

            reply_markup (:obj:`~pyrogram.types.InlineKeyboardMarkup`, *optional*):
                An InlineKeyboardMarkup object.

        Returns:
            :obj:`~pyrogram.types.Message`: On success, the edited message is returned.

        Example:
            .. code-block:: python

                await app.edit_rich_message(chat_id, message_id, "# New title", parse_mode=enums.ParseMode.MARKDOWN)
        """
        r = await self.invoke(
            raw.functions.messages.EditMessage(
                peer=await self.resolve_peer(chat_id),
                id=message_id,
                rich_message=_rich(text, parse_mode, rtl, no_auto_link),
                reply_markup=await reply_markup.write(self) if reply_markup else None
            )
        )

        for i in r.updates:
            if isinstance(i, (raw.types.UpdateEditMessage, raw.types.UpdateEditChannelMessage)):
                return await types.Message._parse(
                    self, i.message,
                    {i.id: i for i in r.users},
                    {i.id: i for i in r.chats}
                )

    async def send_rich_message_draft(
        self: "pyrogram.Client",
        chat_id: Union[int, str],
        text: str,
        parse_mode: "enums.ParseMode" = enums.ParseMode.HTML,
        draft_id: int = None,
        rtl: bool = None,
        no_auto_link: bool = None,
        can_stop: bool = None,
        keep_on_stop: bool = None,
        message_thread_id: int = None
    ) -> int:
        """Stream a partial rich message, e.g. an AI generated reply.

        Call it again with the same *draft_id* and a longer *text* to update the draft.

        .. include:: /_includes/usable-by/users-bots.rst

        Parameters:
            chat_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the target chat.

            text (``str``):
                Text of the draft so far, written in HTML or Markdown.

            parse_mode (:obj:`~pyrogram.enums.ParseMode`, *optional*):
                :obj:`~pyrogram.enums.ParseMode.HTML` (default) or :obj:`~pyrogram.enums.ParseMode.MARKDOWN`.

            draft_id (``int``, *optional*):
                Identifier of the draft to update. A new draft is started if it is omitted.

            rtl (``bool``, *optional*):
                Pass True if the text is written right to left.

            no_auto_link (``bool``, *optional*):
                Pass True to not turn URLs into links automatically.

            can_stop (``bool``, *optional*):
                Pass True to let the user stop the generation.

            keep_on_stop (``bool``, *optional*):
                Pass True to keep the draft when the user stops the generation.

            message_thread_id (``int``, *optional*):
                Unique identifier of a message thread to which the draft belongs.

        Returns:
            ``int``: The identifier of the draft, to use as *draft_id* in the next call.

        Example:
            .. code-block:: python

                draft = await app.send_rich_message_draft(chat_id, "# Thinking")
                await app.send_rich_message_draft(chat_id, "# Thinking\\n\\nDone", draft_id=draft)
        """
        draft_id = draft_id or self.rnd_id()

        await self.invoke(
            raw.functions.messages.SetTyping(
                peer=await self.resolve_peer(chat_id),
                action=raw.types.InputSendMessageRichMessageDraftAction(
                    random_id=draft_id,
                    rich_message=_rich(text, parse_mode, rtl, no_auto_link),
                    can_stop=can_stop,
                    keep_on_stop=keep_on_stop
                ),
                top_msg_id=message_thread_id
            )
        )

        return draft_id
