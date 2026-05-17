from django.urls import path

from .views import (
    ChatListView,
    CreateChatView,
)

urlpatterns = [
    path("", ChatListView.as_view()),
    path("create/", CreateChatView.as_view()),
]