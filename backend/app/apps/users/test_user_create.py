import pytest
from django.urls import reverse

from apps.users.models import User


@pytest.mark.django_db
def test_staff_can_create_user(client):
    admin = User.objects.create_user(
        username="testuser",
        email="test@example.com",
        password="StrongPassword123!",
        is_staff=True
    )

    client.force_login(admin)

    response = client.post(reverse("user_create"), {
        "username": "new_seller",
        "email": "seller@example.com",
        "password1": "SellerPass123!",
        "password2": "SellerPass123!",
        "first_name": "Ivan",
        "last_name": "Petrenko",
        "patronymic": "Test",
        "document_in_passport": "AA123456",
        "nn_in_passport": "1234567890",
    })

    assert response.status_code == 302
    assert User.objects.filter(username="new_seller").exists()


@pytest.mark.django_db
def test_user_create_duplicate_email_shows_error(client):
    admin = User.objects.create_user(
        username="testuser",
        email="test@example.com",
        password="StrongPassword123!",
        is_staff=True
    )

    client.force_login(admin)

    client.post(reverse("user_create"), {
        "username": "new_seller",
        "email": "seller@example.com",
        "password1": "SellerPass123!",
        "password2": "SellerPass123!",
        "first_name": "Ivan",
        "last_name": "Petrenko",
        "patronymic": "Test",
        "document_in_passport": "AA123456",
        "nn_in_passport": "1234567890",
    })

    response = client.post(reverse("user_create"), {
        "username": "another_seller",
        "email": "seller@example.com",
        "password1": "SellerPass123!",
        "password2": "SellerPass123!",
        "first_name": "Ivan",
        "last_name": "Petrenko",
        "patronymic": "Test",
        "document_in_passport": "AA123456",
        "nn_in_passport": "1234567890",
    })

    assert response.status_code == 200
    assert not User.objects.filter(username="another_seller").exists()


@pytest.mark.django_db
def test_user_create_missing_required_field_shows_error(client):
    admin = User.objects.create_user(
        username="testuser",
        email="test@example.com",
        password="StrongPassword123!",
        is_staff=True
    )

    client.force_login(admin)

    response = client.post(reverse("user_create"), {
        "username": "",
        "email": "seller@example.com",
        "password1": "SellerPass123!",
        "password2": "SellerPass123!",
        "first_name": "Ivan",
        "last_name": "Petrenko",
        "patronymic": "Test",
        "document_in_passport": "AA123456",
        "nn_in_passport": "1234567890",
    })

    assert response.status_code == 200
    assert User.objects.count() == 1


@pytest.mark.django_db
def test_regular_user_cannot_create_user(client, regular_user):
    client.force_login(regular_user)

    response = client.post(reverse("user_create"), {
        "username": "new_seller",
        "email": "seller@example.com",
        "password1": "SellerPass123!",
        "password2": "SellerPass123!",
        "first_name": "Ivan",
        "last_name": "Petrenko",
        "patronymic": "Test",
        "document_in_passport": "AA123456",
        "nn_in_passport": "1234567890",
    })

    assert response.status_code == 302
    assert not User.objects.filter(username="new_seller").exists()
