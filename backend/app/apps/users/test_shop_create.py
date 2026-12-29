import pytest
from django.urls import reverse

from apps.users.models import Shop, User


@pytest.mark.django_db
def test_staff_can_create_shop(client):
    admin = User.objects.create_user(
        username="testuser",
        email="test@example.com",
        password="StrongPassword123!",
        is_staff=True
    )

    client.force_login(admin)

    response = client.post(reverse("shop_create"), {
        "title": "regular_shop",
        "description": "good shop",
    })

    assert response.status_code == 302
    assert Shop.objects.filter(title="regular_shop").exists()


@pytest.mark.django_db
def test_shop_create_empty_title_shows_error(client):
    admin = User.objects.create_user(
        username="testuser",
        email="test@example.com",
        password="StrongPassword123!",
        is_staff=True
    )

    client.force_login(admin)

    response = client.post(reverse("shop_create"), {
        "title": "",
        "description": "good shop",
    })

    assert response.status_code == 200
    assert not Shop.objects.filter(title="").exists()
