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

from typing import Optional, Union

import pyrogram
from pyrogram import raw, types


class PollOptions:
    async def _poll_after_edit(self: "pyrogram.Client", chat_id, message_id, r) -> "types.Poll":
        for update in getattr(r, "updates", []):
            if isinstance(update, raw.types.UpdateMessagePoll) and update.poll is not None:
                return types.Poll._parse(self, update)

        return (await self.get_messages(chat_id, message_id)).poll

    async def add_poll_option(
        self: "pyrogram.Client",
        chat_id: Union[int, str],
        message_id: int,
        text: str
    ) -> "types.Poll":
        """Add an option to a poll that allows it.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            chat_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the target chat.

            message_id (``int``):
                Identifier of the poll message.

            text (``str``):
                Text of the new option.

        Returns:
            :obj:`~pyrogram.types.Poll`: The updated poll.

        Example:
            .. code-block:: python

                await app.add_poll_option(chat_id, message_id, "Another option")
        """
        r = await self.invoke(
            raw.functions.messages.AddPollAnswer(
                peer=await self.resolve_peer(chat_id),
                msg_id=message_id,
                answer=raw.types.PollAnswer(
                    text=raw.types.TextWithEntities(text=text, entities=[]),
                    option=b""
                )
            )
        )

        return await self._poll_after_edit(chat_id, message_id, r)

    async def delete_poll_option(
        self: "pyrogram.Client",
        chat_id: Union[int, str],
        message_id: int,
        option: int
    ) -> "types.Poll":
        """Delete an option of a poll.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            chat_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the target chat.

            message_id (``int``):
                Identifier of the poll message.

            option (``int``):
                0-based index of the option to delete.

        Returns:
            :obj:`~pyrogram.types.Poll`: The updated poll.

        Example:
            .. code-block:: python

                await app.delete_poll_option(chat_id, message_id, 2)
        """
        poll = (await self.get_messages(chat_id, message_id)).poll
        r = await self.invoke(
            raw.functions.messages.DeletePollAnswer(
                peer=await self.resolve_peer(chat_id),
                msg_id=message_id,
                option=poll.options[option].data
            )
        )

        return await self._poll_after_edit(chat_id, message_id, r)

    async def get_poll_votes(
        self: "pyrogram.Client",
        chat_id: Union[int, str],
        message_id: int,
        option: Optional[int] = None,
        offset: str = "",
        limit: int = 50
    ) -> "types.PollVotes":
        """Get who voted in a poll with public voters.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            chat_id (``int`` | ``str``):
                Unique identifier (int) or username (str) of the target chat.

            message_id (``int``):
                Identifier of the poll message.

            option (``int``, *optional*):
                0-based index of an option, to get only the votes for it.

            offset (``str``, *optional*):
                ``next_offset`` of the previous page.

            limit (``int``, *optional*):
                Maximum number of votes to return.

        Returns:
            :obj:`~pyrogram.types.PollVotes`: The votes.

        Example:
            .. code-block:: python

                votes = await app.get_poll_votes(chat_id, message_id)
                for v in votes.votes:
                    print(v.chat.first_name, v.option_ids)
        """
        poll = (await self.get_messages(chat_id, message_id)).poll
        r = await self.invoke(
            raw.functions.messages.GetPollVotes(
                peer=await self.resolve_peer(chat_id),
                id=message_id,
                option=poll.options[option].data if option is not None else None,
                offset=offset or None,
                limit=limit
            )
        )

        return types.PollVotes._parse(self, poll, r)
