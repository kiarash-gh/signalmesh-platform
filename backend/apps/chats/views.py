from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Chat
from .serializers import (
    ChatSerializer,
    CreateChatSerializer,
)
from .services import ChatService


class ChatListView(generics.ListAPIView):

    serializer_class = ChatSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Chat.objects.filter(
            members__user=self.request.user
        ).distinct()


class CreateChatView(generics.CreateAPIView):

    serializer_class = CreateChatSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        ChatService.create_chat(
            creator=self.request.user,
            validated_data=serializer.validated_data,
        )