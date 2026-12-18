import ipaddress
import time

from django.conf import settings
from django.core.cache import cache
from django.utils.crypto import salted_hmac


def callback_rate_allowed(request):

    if settings.IS_RENDER:
        raw_ip = request.META.get(
            "HTTP_CF_CONNECTING_IP", ""
        )
    else:
        raw_ip = request.META.get("REMOTE_ADDR", "")

    try:
        ip = str(ipaddress.ip_address(raw_ip.strip()))
    except ValueError:
        return False

    window = settings.CALLBACK_RATE_WINDOW
    bucket = int(time.time()) // window

    digest = salted_hmac(
        "callback-rate-limit",
        f"{ip}:{bucket}",
        algorithm="sha256",
    ).hexdigest()

    key = f"callback-rate:{digest}"

    cache.add(key, 0, timeout=window)

    try:
        count = cache.incr(key)
    except ValueError:
        return False

    return count <= settings.CALLBACK_RATE_LIMIT
