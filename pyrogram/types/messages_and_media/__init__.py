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

from .alternative_video import AlternativeVideo
from .animation import Animation
from .audio import Audio
from .contact import Contact
from .dice import Dice
from .document import Document
from .game import Game
from .giveaway import Giveaway
from .location import Location
from .message import Message
from .message_entity import MessageEntity
from .poll_link import PollLink
from .photo import Photo
from .poll import Poll
from .poll_option import PollOption
from .reaction import Reaction
from .sticker import Sticker
from .story import Story
from .stripped_thumbnail import StrippedThumbnail
from .thumbnail import Thumbnail
from .venue import Venue
from .video import Video
from .video_note import VideoNote
from .voice import Voice
from .web_app_data import WebAppData
from .web_page import WebPage
from .link_preview_options import LinkPreviewOptions
from .message_reactions import MessageReactions
from .star_gift import StarGift, StarGiftUnique
from .poll_stats import PollStats
from .poll_vote import PollVote
from .poll_votes import PollVotes
from .transcription_model import TranscriptionModel
from .voip_model import VoipModel
from .resale_gifts import ResaleGifts
from .rich_message import RichMessage
from .ephemeral_message import EphemeralMessage
from .stats_graph import StatsGraph
from .web_view_result import WebViewResult
from .callback_answer import CallbackAnswer
from .widget import Widget
from .widget_data_update import WidgetDataUpdate
from .transcribed_audio import TranscribedAudio
from .transcription_update import TranscriptionUpdate
from .transcription_timestamp import TranscriptionTimestamp
from .video_note_event import VideoNoteEvent, VideoNoteRect
from .map_index import MapIndex

__all__ = [
    "Animation", "Audio", "Contact", "Document", "Game", "Location", "Message", "MessageEntity", "Photo", "Thumbnail",
    "StrippedThumbnail", "Poll", "PollLink", "PollOption", "Sticker", "Venue", "Video", "VideoNote", "Voice",
    "WebPage", "LinkPreviewOptions", "Dice", "Reaction", "WebAppData", "MessageReactions", "Story", "Giveaway", "AlternativeVideo",
    "StarGift", "StarGiftUnique", "PollStats", "PollVote", "PollVotes", "ResaleGifts", "RichMessage", "EphemeralMessage", "StatsGraph", "TranscriptionModel", "VoipModel",
    "WebViewResult", "CallbackAnswer", "Widget",
    "WidgetDataUpdate", "TranscribedAudio", "TranscriptionUpdate", "TranscriptionTimestamp", "VideoNoteEvent", "VideoNoteRect", "MapIndex",
]
