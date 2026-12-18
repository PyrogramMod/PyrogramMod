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

from pyrogram import raw
from ..object import Object


class TranscriptionTimestamp(Object):
    """Start time of one word of a transcription.

    Parameters:
        offset (``int``):
            Offset of the word in the transcribed text, in UTF-16 code units.

        time (``int``):
            Time the word is spoken in the audio, in milliseconds.
    """

    def __init__(self, *, offset: int, time: int):
        super().__init__()

        self.offset = offset
        self.time = time

    @staticmethod
    def _parse(timestamp: "raw.types.TranscriptionTimestamp") -> "TranscriptionTimestamp":
        return TranscriptionTimestamp(offset=timestamp.offset, time=timestamp.time_ms)

    @staticmethod
    def _parse_list(timestamps) -> list:
        return [TranscriptionTimestamp._parse(t) for t in timestamps] if timestamps else None

    def write(self) -> "raw.types.TranscriptionTimestamp":
        return raw.types.TranscriptionTimestamp(offset=self.offset, time_ms=self.time)
