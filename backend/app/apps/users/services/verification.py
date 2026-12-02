from datetime import timedelta

from django.db import transaction
from django.utils import timezone

from apps.users.models import EmailVerificationCode
from apps.users.tasks import send_verification_email
from apps.users.utils import generate_verification_code


VERIFICATION_CODE_TTL = timedelta(minutes=10)


def issue_verification_code(user):
    code = generate_verification_code()

    EmailVerificationCode.objects.update_or_create(
        user=user,
        defaults={
            "code": code,
            "expires_at": timezone.now() + VERIFICATION_CODE_TTL,
            "attempts": 0,
            "last_sent_at": timezone.now(),
        },
    )

    transaction.on_commit(
        lambda: send_verification_email.delay(user.id, code)
    )
