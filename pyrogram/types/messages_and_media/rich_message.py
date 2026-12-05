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
from ..object import Object


def _rich_text(text) -> str:
    if text is None:
        return ""

    if isinstance(text, raw.types.TextPlain):
        return text.text

    if isinstance(text, raw.types.TextConcat):
        return "".join(_rich_text(t) for t in text.texts)

    if isinstance(text, raw.types.TextMath):
        return text.source

    if isinstance(text, raw.types.TextCustomEmoji):
        return text.alt

    return _rich_text(getattr(text, "text", None))


def _list_item(item, prefix: str) -> str:
    if isinstance(item, (raw.types.PageListItemText, raw.types.PageListOrderedItemText)):
        body = _rich_text(item.text)
    else:
        body = _blocks(item.blocks)

    return f"{prefix}{body}"


def _blocks(blocks) -> str:
    lines = []

    for block in blocks:
        if isinstance(block, raw.types.PageBlockList):
            lines.extend(_list_item(i, "- ") for i in block.items)
        elif isinstance(block, raw.types.PageBlockOrderedList):
            lines.extend(_list_item(i, f"{i.num or n}. ") for n, i in enumerate(block.items, 1))
        elif isinstance(block, raw.types.PageBlockDivider):
            lines.append("---")
        elif isinstance(block, raw.types.PageBlockDetails):
            lines.append(_rich_text(block.title))
            lines.append(_blocks(block.blocks))
        elif isinstance(block, raw.types.PageBlockAuthorDate):
            lines.append(_rich_text(block.author))
        elif isinstance(block, raw.types.PageBlockMath):
            lines.append(block.source)
        elif isinstance(block, (raw.types.PageBlockBlockquote, raw.types.PageBlockPullquote)):
            lines.append(_rich_text(block.text))
            lines.append(_rich_text(block.caption))
        elif hasattr(block, "text"):
            lines.append(_rich_text(block.text))

    return "\n".join(line for line in lines if line)


class RichMessage(Object):
    """A message made of rich text blocks.

    Parameters:
        text (``str``):
            Plain text of the message: titles, paragraphs, lists, quotes and so on, one per line.
            Formatting, tables, embeds and other blocks are left out.

        is_rtl (``bool``):
            The text is written right to left.

        is_partial (``bool``):
            The message is partial, the rest has to be fetched.

        photos (List of :obj:`~pyrogram.types.Photo`):
            Photos used in the message.

        documents (List of :obj:`~pyrogram.types.Document`):
            Documents used in the message.
    """

    def __init__(
        self, *,
        text: str,
        is_rtl: bool,
        is_partial: bool,
        photos: List["types.Photo"],
        documents: List["types.Document"]
    ):
        super().__init__()

        self.text = text
        self.is_rtl = is_rtl
        self.is_partial = is_partial
        self.photos = photos
        self.documents = documents

    @staticmethod
    def _parse(client: "pyrogram.Client", message: raw.types.RichMessage) -> "RichMessage":
        def file_name(document):
            return next(
                (a.file_name for a in document.attributes if isinstance(a, raw.types.DocumentAttributeFilename)),
                None
            )

        return RichMessage(
            text=_blocks(message.blocks),
            is_rtl=bool(message.rtl),
            is_partial=bool(message.part),
            photos=types.List(
                types.Photo._parse(client, p) for p in message.photos or [] if isinstance(p, raw.types.Photo)
            ),
            documents=types.List(
                types.Document._parse(client, d, file_name(d))
                for d in message.documents or []
                if isinstance(d, raw.types.Document)
            )
        )
