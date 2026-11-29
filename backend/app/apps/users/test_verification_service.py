import pytest

from apps.users.services.verification import issue_verification_code
from apps.users.models import EmailVerificationCode
from django.utils import timezone
from django.contrib.auth import get_user_model
from unittest.mock import patch


@pytest.mark.django_db(transaction=True)
def test_issue_verification_code_creates_code_and_queues_email():
    user = get_user_model().objects.create(
        username="testuser",
        email="test@example.com",
        password="StrongPassword123!"
    )

    with patch("apps.users.services.verification.send_verification_email.delay") as mock_delay:
        issue_verification_code(user)

    verification = EmailVerificationCode.objects.get(user=user)

    assert verification.attempts == 0
    assert verification.expires_at > timezone.now()
    assert len(verification.code) == 6
    assert verification.code.isdigit()
    mock_delay.assert_called_once_with(user.id, verification.code)
