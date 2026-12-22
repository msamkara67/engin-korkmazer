"""Send the www host to the canonical bare domain so Google indexes one copy."""
from django.http import HttpResponsePermanentRedirect

CANONICAL_HOST = "enginkorkmazer.com"
REDIRECT_HOSTS = {"www.enginkorkmazer.com"}


class CanonicalHostMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        host = request.get_host().split(":")[0].lower()
        if host in REDIRECT_HOSTS:
            return HttpResponsePermanentRedirect(f"https://{CANONICAL_HOST}{request.get_full_path()}")
        return self.get_response(request)
