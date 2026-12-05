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

from .on_callback_query import OnCallbackQuery
from .on_chat_join_request import OnChatJoinRequest
from .on_guard_bot_query import OnGuardBotQuery
from .on_widget_query import OnWidgetQuery
from .on_widget_data import OnWidgetData
from .on_transcription import OnTranscription
from .on_forum_topic_updated import OnForumTopicUpdated
from .on_chat_member_updated import OnChatMemberUpdated
from .on_chosen_inline_result import OnChosenInlineResult
from .on_deleted_messages import OnDeletedMessages
from .on_disconnect import OnDisconnect
from .on_edited_message import OnEditedMessage
from .on_inline_query import OnInlineQuery
from .on_message import OnMessage
from .on_poll import OnPoll
from .on_raw_update import OnRawUpdate
from .on_user_status import OnUserStatus
from .on_bot_stars_subscription import OnBotStarsSubscription
from .on_feed_settings import OnFeedSettings
from .on_ephemeral_message import OnEphemeralMessage
from .on_edited_ephemeral_message import OnEditedEphemeralMessage
from .on_sim_bind_state import OnSimBindState


class Decorators(
    OnMessage,
    OnEditedMessage,
    OnDeletedMessages,
    OnCallbackQuery,
    OnRawUpdate,
    OnDisconnect,
    OnUserStatus,
    OnInlineQuery,
    OnPoll,
    OnChosenInlineResult,
    OnChatMemberUpdated,
    OnChatJoinRequest,
    OnGuardBotQuery,
    OnWidgetQuery,
    OnWidgetData,
    OnTranscription,
    OnForumTopicUpdated,
    OnBotStarsSubscription,
    OnFeedSettings,
    OnEphemeralMessage,
    OnEditedEphemeralMessage,
    OnSimBindState,
):
    pass
