from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from chat import views


urlpatterns = [
    path("", views.start, name='start_page'),
    path("home", views.home, name='home'),
    path("chat/file-upload/<chat_name>", views.chat_file_upload, name="chat-file-upload")
] + static(settings
           .MEDIA_URL, document_root=settings.MEDIA_ROOT)
