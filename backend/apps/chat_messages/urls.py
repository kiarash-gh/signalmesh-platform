from django.urls import path

from .views import MessageListCreateView

urlpatterns = [
    path(
        "chat/<uuid:chat_id>/",
        MessageListCreateView.as_view(),
    ),
]