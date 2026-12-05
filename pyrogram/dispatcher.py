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

import asyncio
import inspect
import logging
from collections import OrderedDict

import pyrogram
from pyrogram import utils
from pyrogram.handlers import (
    CallbackQueryHandler, MessageHandler, EditedMessageHandler, DeletedMessagesHandler,
    UserStatusHandler, RawUpdateHandler, InlineQueryHandler, PollHandler,
    ChosenInlineResultHandler, ChatMemberUpdatedHandler, ChatJoinRequestHandler,
    GuardBotQueryHandler, WidgetQueryHandler, WidgetDataHandler, TranscriptionHandler, ForumTopicUpdatedHandler,
    BotStarsSubscriptionHandler, FeedSettingsHandler, SimBindStateHandler, EphemeralMessageHandler, EditedEphemeralMessageHandler,
)
from pyrogram.raw.types import (
    UpdateNewMessage, UpdateNewChannelMessage, UpdateNewScheduledMessage,
    UpdateEditMessage, UpdateEditChannelMessage,
    UpdateDeleteMessages, UpdateDeleteChannelMessages,
    UpdateBotCallbackQuery, UpdateInlineBotCallbackQuery,
    UpdateUserStatus, UpdateBotInlineQuery, UpdateMessagePoll,
    UpdateBotInlineSend, UpdateChatParticipant, UpdateChannelParticipant,
    UpdateBotChatInviteRequester, UpdateBotGuestChatQuery,
    UpdateBotStarsSubscription,
    UpdateBotWidgetQuery, UpdateInlineBotWidgetQuery, UpdateBotWidgetCopyQuery, UpdateBotProfileWidgetQuery,
    UpdateBotProfileWidgetData,
    UpdateMessageWidgetData, UpdateTranscribedAudio, UpdateTranscribedAudioFile, UpdateEditForumTopic,
    UpdateForYouSettings, UpdateSimBindState, UpdateNewEphemeralMessage, UpdateEditEphemeralMessage,
)

log = logging.getLogger(__name__)


class Dispatcher:
    NEW_MESSAGE_UPDATES = (UpdateNewMessage, UpdateNewChannelMessage, UpdateNewScheduledMessage)
    EDIT_MESSAGE_UPDATES = (UpdateEditMessage, UpdateEditChannelMessage)
    DELETE_MESSAGES_UPDATES = (UpdateDeleteMessages, UpdateDeleteChannelMessages)
    CALLBACK_QUERY_UPDATES = (UpdateBotCallbackQuery, UpdateInlineBotCallbackQuery)
    CHAT_MEMBER_UPDATES = (UpdateChatParticipant, UpdateChannelParticipant)
    USER_STATUS_UPDATES = (UpdateUserStatus,)
    BOT_INLINE_QUERY_UPDATES = (UpdateBotInlineQuery,)
    POLL_UPDATES = (UpdateMessagePoll,)
    CHOSEN_INLINE_RESULT_UPDATES = (UpdateBotInlineSend,)
    CHAT_JOIN_REQUEST_UPDATES = (UpdateBotChatInviteRequester,)
    GUARD_BOT_QUERY_UPDATES = (UpdateBotGuestChatQuery,)
    WIDGET_QUERY_UPDATES = (UpdateBotWidgetQuery, UpdateInlineBotWidgetQuery, UpdateBotWidgetCopyQuery, UpdateBotProfileWidgetQuery)
    WIDGET_DATA_UPDATES = (UpdateMessageWidgetData, UpdateBotProfileWidgetData)
    TRANSCRIPTION_UPDATES = (UpdateTranscribedAudio, UpdateTranscribedAudioFile)
    FORUM_TOPIC_UPDATES = (UpdateEditForumTopic,)
    BOT_STARS_SUBSCRIPTION_UPDATES = (UpdateBotStarsSubscription,)
    FEED_SETTINGS_UPDATES = (UpdateForYouSettings,)
    EPHEMERAL_MESSAGE_UPDATES = (UpdateNewEphemeralMessage,)
    EDITED_EPHEMERAL_MESSAGE_UPDATES = (UpdateEditEphemeralMessage,)
    SIM_BIND_STATE_UPDATES = (UpdateSimBindState,)

    def __init__(self, client: "pyrogram.Client"):
        self.client = client
        self.loop = None

        self.handler_worker_tasks = []
        self.locks_list = []

        self.updates_queue = asyncio.Queue()
        self.groups = OrderedDict()

        async def message_parser(update, users, chats):
            return (
                await pyrogram.types.Message._parse(self.client, update.message, users, chats,
                                                    isinstance(update, UpdateNewScheduledMessage)),
                MessageHandler
            )

        async def edited_message_parser(update, users, chats):
            # Edited messages are parsed the same way as new messages, but the handler is different
            parsed, _ = await message_parser(update, users, chats)

            return (
                parsed,
                EditedMessageHandler
            )

        async def deleted_messages_parser(update, users, chats):
            return (
                utils.parse_deleted_messages(self.client, update),
                DeletedMessagesHandler
            )

        async def callback_query_parser(update, users, chats):
            return (
                await pyrogram.types.CallbackQuery._parse(self.client, update, users),
                CallbackQueryHandler
            )

        async def user_status_parser(update, users, chats):
            return (
                pyrogram.types.User._parse_user_status(self.client, update),
                UserStatusHandler
            )

        async def inline_query_parser(update, users, chats):
            return (
                pyrogram.types.InlineQuery._parse(self.client, update, users),
                InlineQueryHandler
            )

        async def poll_parser(update, users, chats):
            return (
                pyrogram.types.Poll._parse_update(self.client, update),
                PollHandler
            )

        async def chosen_inline_result_parser(update, users, chats):
            return (
                pyrogram.types.ChosenInlineResult._parse(self.client, update, users),
                ChosenInlineResultHandler
            )

        async def chat_member_updated_parser(update, users, chats):
            return (
                pyrogram.types.ChatMemberUpdated._parse(self.client, update, users, chats),
                ChatMemberUpdatedHandler
            )

        async def chat_join_request_parser(update, users, chats):
            return (
                pyrogram.types.ChatJoinRequest._parse(self.client, update, users, chats),
                ChatJoinRequestHandler
            )

        async def guard_bot_query_parser(update, users, chats):
            return (
                await pyrogram.types.GuardBotQuery._parse(self.client, update, users, chats),
                GuardBotQueryHandler,
            )

        async def widget_query_parser(update, users, chats):
            return (
                pyrogram.types.WidgetQuery._parse(self.client, update, users, chats),
                WidgetQueryHandler
            )

        async def widget_data_parser(update, users, chats):
            return (
                pyrogram.types.WidgetDataUpdate._parse(self.client, update, users, chats),
                WidgetDataHandler
            )

        async def transcription_parser(update, users, chats):
            return (
                pyrogram.types.TranscriptionUpdate._parse(self.client, update, users, chats),
                TranscriptionHandler
            )

        async def forum_topic_parser(update, users, chats):
            return (
                pyrogram.types.ForumTopicUpdated._parse(self.client, update, users, chats),
                ForumTopicUpdatedHandler
            )

        async def bot_stars_subscription_parser(update, users, chats):
            return (
                pyrogram.types.BotStarsSubscription._parse(self.client, update),
                BotStarsSubscriptionHandler,
            )

        async def feed_settings_parser(update, users, chats):
            return (
                pyrogram.types.FeedSettings._parse(update.settings),
                FeedSettingsHandler
            )

        async def ephemeral_message_parser(update, users, chats):
            return (
                await pyrogram.types.EphemeralMessage._parse(self.client, update.message, users, chats),
                EphemeralMessageHandler
            )

        async def edited_ephemeral_message_parser(update, users, chats):
            return (
                await pyrogram.types.EphemeralMessage._parse(self.client, update.message, users, chats),
                EditedEphemeralMessageHandler
            )

        async def sim_bind_state_parser(update, users, chats):
            return (
                pyrogram.types.SimBindState._parse(update.state),
                SimBindStateHandler
            )

        self.update_parsers = {
            Dispatcher.NEW_MESSAGE_UPDATES: message_parser,
            Dispatcher.EDIT_MESSAGE_UPDATES: edited_message_parser,
            Dispatcher.DELETE_MESSAGES_UPDATES: deleted_messages_parser,
            Dispatcher.CALLBACK_QUERY_UPDATES: callback_query_parser,
            Dispatcher.USER_STATUS_UPDATES: user_status_parser,
            Dispatcher.BOT_INLINE_QUERY_UPDATES: inline_query_parser,
            Dispatcher.POLL_UPDATES: poll_parser,
            Dispatcher.CHOSEN_INLINE_RESULT_UPDATES: chosen_inline_result_parser,
            Dispatcher.CHAT_MEMBER_UPDATES: chat_member_updated_parser,
            Dispatcher.CHAT_JOIN_REQUEST_UPDATES: chat_join_request_parser,
            Dispatcher.GUARD_BOT_QUERY_UPDATES: guard_bot_query_parser,
            Dispatcher.WIDGET_QUERY_UPDATES: widget_query_parser,
            Dispatcher.WIDGET_DATA_UPDATES: widget_data_parser,
            Dispatcher.TRANSCRIPTION_UPDATES: transcription_parser,
            Dispatcher.FORUM_TOPIC_UPDATES: forum_topic_parser,
            Dispatcher.BOT_STARS_SUBSCRIPTION_UPDATES: bot_stars_subscription_parser,
            Dispatcher.FEED_SETTINGS_UPDATES: feed_settings_parser,
            Dispatcher.EPHEMERAL_MESSAGE_UPDATES: ephemeral_message_parser,
            Dispatcher.EDITED_EPHEMERAL_MESSAGE_UPDATES: edited_ephemeral_message_parser,
            Dispatcher.SIM_BIND_STATE_UPDATES: sim_bind_state_parser,
        }

        self.update_parsers = {key: value for key_tuple, value in self.update_parsers.items() for key in key_tuple}

    async def start(self):
        if not self.client.no_updates:
            loop = asyncio.get_running_loop()
            self.loop = loop

            for i in range(self.client.workers):
                self.locks_list.append(asyncio.Lock())

                task = loop.create_task(self.handler_worker(self.locks_list[-1]))

                # Avoid noisy \"Task was destroyed but it is pending\" warnings when the loop exits abruptly.
                if hasattr(task, "_log_destroy_pending"):
                    task._log_destroy_pending = False

                self.handler_worker_tasks.append(task)

            log.info("Started %s HandlerTasks", self.client.workers)

            if not self.client.skip_updates:
                await self.client.recover_gaps()

    async def stop(self):
        if not self.client.no_updates:
            for i in range(self.client.workers):
                self.updates_queue.put_nowait(None)

            for i in self.handler_worker_tasks:
                await i

            self.handler_worker_tasks.clear()
            self.groups.clear()

            log.info("Stopped %s HandlerTasks", self.client.workers)

            self.loop = None

    def add_handler(self, handler, group: int):
        if self.loop is None or not self.handler_worker_tasks:
            if group not in self.groups:
                self.groups[group] = []
                self.groups = OrderedDict(sorted(self.groups.items()))

            self.groups[group].append(handler)
            return

        async def fn():
            for lock in self.locks_list:
                await lock.acquire()

            try:
                if group not in self.groups:
                    self.groups[group] = []
                    self.groups = OrderedDict(sorted(self.groups.items()))

                self.groups[group].append(handler)
            finally:
                for lock in self.locks_list:
                    lock.release()

        self.loop.create_task(fn())

    def remove_handler(self, handler, group: int):
        if self.loop is None or not self.handler_worker_tasks:
            if group not in self.groups:
                raise ValueError(f"Group {group} does not exist. Handler was not removed.")

            self.groups[group].remove(handler)
            return

        async def fn():
            for lock in self.locks_list:
                await lock.acquire()

            try:
                if group not in self.groups:
                    raise ValueError(f"Group {group} does not exist. Handler was not removed.")

                self.groups[group].remove(handler)
            finally:
                for lock in self.locks_list:
                    lock.release()

        self.loop.create_task(fn())

    async def handler_worker(self, lock):
        while True:
            packet = await self.updates_queue.get()

            if packet is None:
                break

            try:
                update, users, chats = packet
                parser = self.update_parsers.get(type(update), None)

                parsed_update, handler_type = (
                    await parser(update, users, chats)
                    if parser is not None
                    else (None, type(None))
                )

                async with lock:
                    for group in self.groups.values():
                        for handler in group:
                            args = None

                            if isinstance(handler, handler_type):
                                try:
                                    if await handler.check(self.client, parsed_update):
                                        args = (parsed_update,)
                                except Exception as e:
                                    log.exception(e)
                                    continue

                            elif isinstance(handler, RawUpdateHandler):
                                args = (update, users, chats)

                            if args is None:
                                continue

                            try:
                                if inspect.iscoroutinefunction(handler.callback):
                                    await handler.callback(self.client, *args)
                                else:
                                    await self.loop.run_in_executor(
                                        self.client.executor,
                                        handler.callback,
                                        self.client,
                                        *args
                                    )
                            except pyrogram.StopPropagation:
                                raise
                            except pyrogram.ContinuePropagation:
                                continue
                            except Exception as e:
                                log.exception(e)

                            break
            except pyrogram.StopPropagation:
                pass
            except Exception as e:
                log.exception(e)
