from rest_framework import serializers

from .models import Chat, ChatMember


class ChatSerializer(serializers.ModelSerializer):

    class Meta:
        model = Chat
        fields = [
            "id",
            "type",
            "name",
            "created_at",
        ]


class CreateChatSerializer(serializers.Serializer):

    type = serializers.ChoiceField(
        choices=Chat.ChatType.choices
    )

    name = serializers.CharField(
        required=False
    )

    member_ids = serializers.ListField(
        child=serializers.UUIDField()
    )