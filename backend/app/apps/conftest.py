import pytest
from django.contrib.auth import get_user_model

from apps.users.models import Shop



@pytest.fixture
def regular_user(db):
    User = get_user_model()
    return User.objects.create_user(
        username="regular_user",
        password="testpass12345",
        email="example@.com",
        first_name="Regular",
        last_name="User",
        patronymic="Test",
        document_in_passport="AA123456",
        nn_in_passport="1234567890",
    )


@pytest.fixture
def regular_shop(db):
    return Shop.objects.create(
        title="regular_shop",
        poster="",
        description="good shop",
        opening_hours="00:00",
    )


@pytest.fixture
def regular_liking_user(db):
    User = get_user_model()
    return User.objects.create_user(
        username="regular_liking_user",
        password="testpass12345",
        first_name="Liking",
        last_name="User",
    )
