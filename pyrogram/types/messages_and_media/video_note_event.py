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

from typing import Optional

from pyrogram import raw, enums
from ..object import Object


class VideoNoteRect(Object):
    """Area of a camera track inside a video message.

    Parameters:
        x (``int``):
            Left edge.

        y (``int``):
            Top edge.

        width (``int``):
            Width.

        height (``int``):
            Height.
    """

    def __init__(self, *, x: int, y: int, width: int, height: int):
        super().__init__()

        self.x = x
        self.y = y
        self.width = width
        self.height = height

    @staticmethod
    def _parse(track: "raw.types.VideoMessageMappedTrack") -> Optional["VideoNoteRect"]:
        if track is None:
            return None

        return VideoNoteRect(x=track.rect.x, y=track.rect.y, width=track.rect.w, height=track.rect.h)

    def write(self) -> "raw.types.VideoMessageMappedTrack":
        return raw.types.VideoMessageMappedTrack(
            rect=raw.types.Rect(x=self.x, y=self.y, w=self.width, h=self.height)
        )


class VideoNoteEvent(Object):
    """A change in how a video message is displayed, for example when it was recorded with both cameras.

    Each event sets only the fields of its kind: *shape*, the layout fields (*is_swapped*, *is_pip*),
    the corner fields (*is_pip_left*, *is_pip_bottom*), the position fields (*pip_x*, *pip_y*)
    or the track fields (*primary_track*, *secondary_track*).

    Parameters:
        pts (``int``):
            Presentation timestamp of the event in the video.

        is_instant (``bool``, *optional*):
            True, if the change is applied without animation.

        shape (:obj:`~pyrogram.enums.VideoNoteShape`, *optional*):
            New shape of the video message.

        is_swapped (``bool``, *optional*):
            True, if the two camera tracks are swapped.

        is_pip (``bool``, *optional*):
            True, if the second track is shown as a picture-in-picture.

        is_pip_left (``bool``, *optional*):
            True, if the picture-in-picture is in a left corner.

        is_pip_bottom (``bool``, *optional*):
            True, if the picture-in-picture is in a bottom corner.

        pip_x (``int``, *optional*):
            Horizontal position of the picture-in-picture.

        pip_y (``int``, *optional*):
            Vertical position of the picture-in-picture.

        primary_track (:obj:`~pyrogram.types.VideoNoteRect`, *optional*):
            Area of the main camera track.

        secondary_track (:obj:`~pyrogram.types.VideoNoteRect`, *optional*):
            Area of the second camera track.
    """

    def __init__(
        self, *,
        pts: int,
        is_instant: Optional[bool] = None,
        shape: Optional["enums.VideoNoteShape"] = None,
        is_swapped: Optional[bool] = None,
        is_pip: Optional[bool] = None,
        is_pip_left: Optional[bool] = None,
        is_pip_bottom: Optional[bool] = None,
        pip_x: Optional[int] = None,
        pip_y: Optional[int] = None,
        primary_track: Optional["VideoNoteRect"] = None,
        secondary_track: Optional["VideoNoteRect"] = None
    ):
        super().__init__()

        self.pts = pts
        self.is_instant = is_instant
        self.shape = shape
        self.is_swapped = is_swapped
        self.is_pip = is_pip
        self.is_pip_left = is_pip_left
        self.is_pip_bottom = is_pip_bottom
        self.pip_x = pip_x
        self.pip_y = pip_y
        self.primary_track = primary_track
        self.secondary_track = secondary_track

    @staticmethod
    def _parse(event: "raw.types.VideoMessageTrackEvent") -> "VideoNoteEvent":
        data = event.data
        fields = {}

        if isinstance(data, raw.types.VideoMessageTrackEventDataShape):
            fields = dict(shape=enums.VideoNoteShape(type(data.shape)))
        elif isinstance(data, raw.types.VideoMessageTrackEventDataLayout):
            fields = dict(is_swapped=bool(data.swapped), is_pip=bool(data.pip))
        elif isinstance(data, raw.types.VideoMessageTrackEventDataPipCorner):
            fields = dict(is_pip_left=bool(data.left), is_pip_bottom=bool(data.bottom))
        elif isinstance(data, raw.types.VideoMessageTrackEventDataPipMove):
            fields = dict(pip_x=data.x, pip_y=data.y)
        elif isinstance(data, raw.types.VideoMessageTrackEventDataTrackMap):
            fields = dict(
                primary_track=VideoNoteRect._parse(data.primary),
                secondary_track=VideoNoteRect._parse(data.secondary)
            )

        return VideoNoteEvent(pts=event.pts, is_instant=event.instant or None, **fields)

    def write(self) -> "raw.types.VideoMessageTrackEvent":
        if self.shape is not None:
            data = raw.types.VideoMessageTrackEventDataShape(shape=self.shape.value())
        elif self.is_swapped is not None or self.is_pip is not None:
            data = raw.types.VideoMessageTrackEventDataLayout(swapped=self.is_swapped, pip=self.is_pip)
        elif self.is_pip_left is not None or self.is_pip_bottom is not None:
            data = raw.types.VideoMessageTrackEventDataPipCorner(left=self.is_pip_left, bottom=self.is_pip_bottom)
        elif self.pip_x is not None or self.pip_y is not None:
            data = raw.types.VideoMessageTrackEventDataPipMove(x=self.pip_x or 0, y=self.pip_y or 0)
        elif self.primary_track is not None:
            data = raw.types.VideoMessageTrackEventDataTrackMap(
                primary=self.primary_track.write(),
                secondary=self.secondary_track.write() if self.secondary_track else None
            )
        else:
            raise ValueError("VideoNoteEvent needs one of shape, layout, pip corner, pip position or tracks")

        return raw.types.VideoMessageTrackEvent(pts=self.pts, data=data, instant=self.is_instant)
