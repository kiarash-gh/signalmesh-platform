from django.db import transaction

from .models import Message


class MessageService:

    @staticmethod
    @transaction.atomic
    def create_message(
        *,
        chat,
        sender,
        content,
        message_type="text",
        reply_to=None,
    ):

        message = Message.objects.create(
            chat=chat,
            sender=sender,
            content=content,
            message_type=message_type,
            reply_to=reply_to,
        )

        return message