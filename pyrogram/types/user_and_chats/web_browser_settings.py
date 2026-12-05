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

from pyrogram import raw
from ..object import Object


class WebBrowserSettings(Object):
    """Settings of the in-app web browser.

    Parameters:
        open_external_browser (``bool``):
            Web links are opened in the external browser by default.

        display_close_button (``bool``):
            The close button is shown in the in-app browser.

        external_exceptions (List of ``str``):
            Domains always opened in the external browser.

        inapp_exceptions (List of ``str``):
            Domains always opened in the in-app browser.
    """

    def __init__(
        self, *,
        open_external_browser: bool,
        display_close_button: bool,
        external_exceptions: List[str],
        inapp_exceptions: List[str]
    ):
        super().__init__()

        self.open_external_browser = open_external_browser
        self.display_close_button = display_close_button
        self.external_exceptions = external_exceptions
        self.inapp_exceptions = inapp_exceptions

    @staticmethod
    def _parse(settings: raw.types.account.WebBrowserSettings) -> "WebBrowserSettings":
        return WebBrowserSettings(
            open_external_browser=bool(settings.open_external_browser),
            display_close_button=bool(settings.display_close_button),
            external_exceptions=[e.domain for e in settings.external_exceptions],
            inapp_exceptions=[e.domain for e in settings.inapp_exceptions]
        )
