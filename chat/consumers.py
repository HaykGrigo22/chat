import json

from asgiref.sync import async_to_sync
from channels.generic.websocket import WebsocketConsumer
from django.shortcuts import get_object_or_404
from django.template.loader import render_to_string

from chat.models import Chat, Message


class ChatRoomConsumer(WebsocketConsumer):
    def connect(self):
        self.user = self.scope["user"]
        self.chat_room_name = self.scope["url_route"]["kwargs"]["room_name"]
        self.chat_room = get_object_or_404(Chat, chat_name=self.chat_room_name)

        async_to_sync(self.channel_layer.group_add)(
            self.chat_room_name, self.channel_name
        )

        if self.user not in self.chat_room.user_online.all():
            self.chat_room.user_online.add(self.user)
            self.update_online_users()

        self.accept()

    def disconnect(self, code):
        async_to_sync(self.channel_layer.group_discard)(
            self.chat_room_name, self.channel_name
        )

        if self.user in self.chat_room.user_online.all():
            self.chat_room.user_online.remove(self.user)
            self.update_online_users()

    def receive(self, text_data=None, bytes_data=None):
        text_data_json = json.loads(text_data)
        text = text_data_json["text"]

        message = Message.objects.create(
            text=text,
            author=self.user,
            chat_name=self.chat_room
        )

        event = {
            "type": "message_handler",
            "message_id": message.id
        }

        async_to_sync(self.channel_layer.group_send)(
            self.chat_room_name, event
        )

    def message_handler(self, event):
        message_id = event["message_id"]
        message = Message.objects.get(id=message_id)
        context = {
            'message': message,
            'user': self.user,
        }

        html = render_to_string("partials/chat_message_p.html", context=context)
        self.send(text_data=html)

    def update_online_users(self):
        online_count = self.chat_room.user_online

        event = {
            "type": "online_count_handler",
            "count":online_count.count()
        }

        async_to_sync(self.channel_layer.group_send)(self.chat_room_name, event)

    def online_count_handler(self, event):
        online_count = event["count"] - 1
        html = render_to_string("partials/online_count.html", {"online_count": online_count})

        self.send(text_data=html)
