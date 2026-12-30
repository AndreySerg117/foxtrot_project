import pytest
from django.urls import reverse
from apps.users.models import User, Shop

from apps.users.test_shop_create import make_image


@pytest.mark.django_db
def test_staff_can_edit_shop(client):
    new_title = "new_shop"

    admin = User.objects.create_user(
        username="testuser",
        email="test@example.com",
        password="StrongPassword123!",
        is_staff=True
    )

    client.force_login(admin)

    shop = Shop.objects.create(
        title="regular_shop",
        poster=make_image(),
        description="good shop",
    )

    response = client.post(reverse("shop_edit", args=[shop.pk]), {
        "title": new_title,
        "description": "good shop",
    })

    assert response.status_code == 302
    shop.refresh_from_db()
    assert shop.title == new_title


@pytest.mark.django_db
def test_shop_edit_empty_title_shows_error(client):
    old_title = "regular_shop"

    admin = User.objects.create_user(
        username="testuser",
        email="test@example.com",
        password="StrongPassword123!",
        is_staff=True
    )

    client.force_login(admin)

    shop = Shop.objects.create(
        title=old_title,
        poster=make_image(),
        description="good shop",
    )

    response = client.post(reverse("shop_edit", args=[shop.pk]), {
        "title": "",
        "description": "good shop",
    })

    assert response.status_code == 200
    shop.refresh_from_db()
    assert shop.title == old_title


@pytest.mark.django_db
def test_shop_edit_without_new_poster_keeps_old(client):
    admin = User.objects.create_user(
        username="testuser",
        email="test@example.com",
        password="StrongPassword123!",
        is_staff=True
    )

    client.force_login(admin)

    shop = Shop.objects.create(
        title="regular_shop",
        poster=make_image(),
        description="good shop",
    )

    old_poster = shop.poster.name

    response = client.post(reverse("shop_edit", args=[shop.pk]), {
        "title": "new_shop",
        "description": "good shop",
    })

    assert response.status_code == 302
    shop.refresh_from_db()
    assert shop.poster.name == old_poster
