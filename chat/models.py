import os.path

from django.contrib.auth.models import User
from django.db import models


class Chat(models.Model):
    chat_name = models.CharField(max_length=50, unique=True)
    user_online = models.ManyToManyField(User, related_name="user_online_in_group", blank=True)

    def __str__(self):
        return self.chat_name


class Message(models.Model):
    chat_name = models.ForeignKey(Chat, related_name="messages", on_delete=models.CASCADE)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.CharField(max_length=500, blank=True, null=True)
    file = models.FileField(upload_to="file/", blank=True, null=True)
    created = models.DateTimeField(auto_now_add=True)

    @property
    def filename(self):
        if self.file:
            return os.path.basename(self.file.name)

    def __str__(self):
        if self.text:
            return f"{self.author} wrote : '{self.text}'"
        elif self.file:
            return f"{self.author} sent : '{self.filename}'"

    class Meta:
        ordering = ["-created"]

    @property
    def is_image(self):
        if self.filename.lower().endswith((".jpeg", ".webp", ".svg", ".png")):
            return True
        else:
            return False
