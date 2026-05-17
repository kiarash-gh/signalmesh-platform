import pytest

from rest_framework.test import APIClient

from apps.users.tests.factories import UserFactory


@pytest.mark.django_db
def test_create_chat():

    client = APIClient()

    user = UserFactory()

    client.force_authenticate(user=user)

    response = client.post(
        "/api/v1/chats/create/",
        {
            "type": "group",
            "name": "Test Group",
            "member_ids": [],
        },
        format="json",
    )

    assert response.status_code == 201