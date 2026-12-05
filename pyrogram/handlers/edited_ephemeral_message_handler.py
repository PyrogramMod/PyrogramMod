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

from typing import Callable

from .handler import Handler


class EditedEphemeralMessageHandler(Handler):
    """Handler for updates of an edited ephemeral message.

    It is intended to be used with :meth:`~pyrogram.Client.add_handler`, or use the
    :meth:`~pyrogram.Client.on_edited_ephemeral_message` decorator.

    Parameters:
        callback (``Callable``):
            Function called with *(client, ephemeral_message)* as arguments.

        filters (:obj:`Filters`):
            Filters to restrict which updates reach the callback.

    Other parameters:
        client (:obj:`~pyrogram.Client`):
            The Client itself.

        ephemeral_message (:obj:`~pyrogram.types.EphemeralMessage`):
            The edited ephemeral message.
    """

    def __init__(self, callback: Callable, filters=None):
        super().__init__(callback, filters)
