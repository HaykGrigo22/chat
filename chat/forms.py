from django.forms import ModelForm
from django import forms
from chat.models import Message


class MessageCreateForm(ModelForm):
    class Meta:
        model = Message
        fields = ["text"]
        widgets = {
            "text": forms.TextInput(attrs={
                "placeholder": "Add message here ...",
                "class": "chat-message chat-message-right",
                "maxlength": 300,
                "autofocus": True,
            }),
        }
