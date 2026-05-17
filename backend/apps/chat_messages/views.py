from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from shared.pagination import MessagePagination

from .models import Message
from .serializers import MessageSerializer
from .services import MessageService


class MessageListCreateView(
    generics.ListCreateAPIView
):

    serializer_class = MessageSerializer
    permission_classes = [IsAuthenticated]

    pagination_class = MessagePagination

    def get_queryset(self):

        chat_id = self.kwargs["chat_id"]

        return (
            Message.objects
            .filter(chat_id=chat_id)
            .select_related("sender")
            .order_by("-created_at")
        )

    def perform_create(self, serializer):

        MessageService.create_message(
            chat=serializer.validated_data["chat"],
            sender=self.request.user,
            content=serializer.validated_data["content"],
            message_type=serializer.validated_data.get(
                "message_type",
                "text",
            ),
        )