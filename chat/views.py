from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer
from django.http import HttpResponse, HttpResponseServerError
from django.shortcuts import render, get_object_or_404, redirect

from django.shortcuts import render

from chat.forms import MessageCreateForm
from chat.models import Message, Chat


def home(request):
    chat = get_object_or_404(Chat, chat_name="some_chat")
    messages = chat.messages.all()[:50]

    form = MessageCreateForm()

    if request.htmx:
        form = MessageCreateForm(request.POST)
        print("HTMX? ", bool(request.htmx))
        print("Request method:", request.method)
        print("POST data:", request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.author = request.user
            message.chat_name = chat
            message.save()
            context = {
                "message": message,
                "user": request.user
            }
            return render(request, "partials/chat_message_p.html", context)
        else:
            print(form.errors)

    return render(request, "home.html", {"messages": messages, "chat": chat, "form": form})


def start(request):
    return render(request, "start.html")


def chat_file_upload(request, chat_name):
    chat = get_object_or_404(Chat, chat_name=chat_name)

    if request.method == "POST" and request.htmx and request.FILES:
        print("HTMX + FILE DETECTED")
        file = request.FILES.get("file")
        print("File:", file)

        if file:
            message = Message.objects.create(
                chat_name=chat,
                author=request.user,
                file=file
            )

            from channels.layers import get_channel_layer
            from asgiref.sync import async_to_sync
            channel_layer = get_channel_layer()
            event = {
                "type": "message_handler",
                "message_id": message.id
            }
            async_to_sync(channel_layer.group_send)(chat.chat_name, event)

    return HttpResponse(status=204)