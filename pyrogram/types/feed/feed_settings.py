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

from typing import List, Optional

from pyrogram import raw
from ..object import Object
from ..update import Update


class FeedSettings(Object, Update):
    """Settings of the news feed.

    Parameters:
        exclude_archive (``bool``):
            Archived chats are left out of the feed.

        open_added (``bool``):
            The tab of the added channels is opened by default.

        expanded_view (``bool``):
            Posts are shown expanded.

        filter_ids (List of ``int``):
            Identifiers of the chat folders used as sources.

        translate_to_lang (``str``, *optional*):
            Language code posts of the "For You" feed are translated to.

        do_not_translate_langs (List of ``str``, *optional*):
            Language codes that are never translated.
    """

    def __init__(
        self, *,
        exclude_archive: bool,
        open_added: bool,
        filter_ids: List[int],
        expanded_view: bool = False,
        translate_to_lang: Optional[str] = None,
        do_not_translate_langs: Optional[List[str]] = None
    ):
        super().__init__()

        self.exclude_archive = exclude_archive
        self.open_added = open_added
        self.filter_ids = filter_ids
        self.expanded_view = expanded_view
        self.translate_to_lang = translate_to_lang
        self.do_not_translate_langs = do_not_translate_langs

    @staticmethod
    def _parse(settings: raw.types.FeedSettings) -> "FeedSettings":
        return FeedSettings(
            exclude_archive=bool(settings.exclude_archive),
            open_added=bool(settings.open_added),
            filter_ids=settings.filter_ids,
            expanded_view=bool(settings.expanded_view),
            translate_to_lang=settings.for_you_translate_to_lang,
            do_not_translate_langs=settings.for_you_do_not_translate_langs
        )
