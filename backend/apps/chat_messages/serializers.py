from rest_framework import serializers

from apps.chats.models import ChatMember
from .models import Message


class MessageSerializer(serializers.ModelSerializer):

    class Meta:
        model = Message
        fields = [
            "id",
            "chat",
            "content",
            "message_type",
            "created_at",
        ]

    def validate_chat(self, chat):

        user = self.context["request"].user

        if not ChatMember.objects.filter(
            chat=chat,
            user=user,
        ).exists():

            raise serializers.ValidationError(
                "You are not a member of this chat."
            )

        return chat