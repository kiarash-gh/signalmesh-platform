from .models import Chat


class ChatSelector:

    @staticmethod
    def get_user_chats(user):

        return (
            Chat.objects
            .filter(
                members__user=user
            )
            .prefetch_related(
                "members",
            )
            .distinct()
        )