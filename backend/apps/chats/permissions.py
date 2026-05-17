from rest_framework.permissions import BasePermission

from .models import ChatMember


class IsChatMember(BasePermission):

    def has_object_permission(
        self,
        request,
        view,
        obj,
    ):

        return ChatMember.objects.filter(
            chat=obj,
            user=request.user,
        ).exists()