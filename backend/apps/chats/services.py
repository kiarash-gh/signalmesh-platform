from django.contrib.auth import get_user_model
from django.db import transaction

from .models import Chat, ChatMember

User = get_user_model()


class ChatService:

    @staticmethod
    @transaction.atomic
    def create_direct_chat(
        *,
        creator,
        target_user,
    ):

        existing_chat = (
            Chat.objects
            .filter(
                type=Chat.ChatType.DIRECT,
                members__user=creator,
            )
            .filter(
                members__user=target_user,
            )
            .distinct()
            .first()
        )

        if existing_chat:
            return existing_chat

        chat = Chat.objects.create(
            type=Chat.ChatType.DIRECT,
            created_by=creator,
        )

        ChatMember.objects.bulk_create([
            ChatMember(
                chat=chat,
                user=creator,
                role=ChatMember.Role.ADMIN,
            ),
            ChatMember(
                chat=chat,
                user=target_user,
            ),
        ])

        return chat

    @staticmethod
    @transaction.atomic
    def create_group_chat(
        *,
        creator,
        name,
        members,
    ):

        chat = Chat.objects.create(
            type=Chat.ChatType.GROUP,
            name=name,
            created_by=creator,
        )

        memberships = [
            ChatMember(
                chat=chat,
                user=creator,
                role=ChatMember.Role.ADMIN,
            )
        ]

        for member in members:
            memberships.append(
                ChatMember(
                    chat=chat,
                    user=member,
                )
            )

        ChatMember.objects.bulk_create(memberships)

        return chat