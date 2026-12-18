from datetime import timedelta

from django.conf import settings
from django.utils import timezone

from .models import CallbackRequest


def expired_callback_requests():
    cutoff = timezone.now() - timedelta(
        days=settings.CALLBACK_RETENTION_DAYS
    )

    return CallbackRequest.objects.filter(
        created_at__lte=cutoff
    )


def purge_expired_callback_requests():
    deleted, _ = expired_callback_requests().delete()
    return deleted
