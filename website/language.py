"""Language preference for public pages. Network location is only a hint."""
from bisect import bisect_right
from functools import lru_cache
from ipaddress import ip_address, ip_network
import json
from pathlib import Path
import re

from django.http import HttpResponseRedirect
from django.middleware.locale import LocaleMiddleware
from django.utils.cache import patch_cache_control, patch_vary_headers
from django.utils.translation import get_language, get_language_from_request

ROOT = Path(__file__).parent
ENGLISH = json.loads((ROOT / "en.json").read_text(encoding="utf-8"))
ARABIC = json.loads((ROOT / "ar.json").read_text(encoding="utf-8"))

TRANSLATIONS = {
    "en": ENGLISH,
    "ar": ARABIC,
}


def localize_text(text):
    language = get_language()
    return TRANSLATIONS.get(language, {}).get(text, text)


@lru_cache(maxsize=1)
def turkey_ranges():
    # RIPEstat country-resource-list, 2026-12-15, collapsed and sorted per family.
    # https://stat.ripe.net/data/country-resource-list/data.json?resource=tr&v4_format=prefix
    ranges = {4: [], 6: []}
    for line in (ROOT / "tr-networks.txt").read_text().splitlines():
        network = ip_network(line)
        ranges[network.version].append((int(network.network_address), int(network.broadcast_address)))
    return ranges


# Search engine crawlers must see each URL's own language. Google advises against
# redirecting crawlers by IP or Accept-Language; hreflang links handle language.
CRAWLER_AGENT = re.compile(
    r"googlebot|google-inspectiontool|storebot-google|adsbot-google|mediapartners-google|"
    r"bingbot|yandex|duckduckbot|baiduspider|applebot|petalbot",
    re.IGNORECASE,
)


def is_crawler(request):
    return bool(CRAWLER_AGENT.search(request.headers.get("User-Agent", "")))


def prefers_english(request):
    country = request.headers.get("CF-IPCountry", "").upper()
    if len(country) == 2 and country.isalpha() and country != "XX":
        return country != "TR"
    forwarded = request.headers.get("X-Forwarded-For", "").split(",")[0].strip()
    client = request.headers.get("CF-Connecting-IP") or forwarded or request.META.get("REMOTE_ADDR")
    try:
        address = ip_address(client)
    except ValueError:
        address = None
    if address and address.is_global:
        address = getattr(address, "ipv4_mapped", None) or address
        ranges = turkey_ranges()[address.version]
        index = bisect_right(ranges, (int(address) + 1,)) - 1
        return index < 0 or int(address) > ranges[index][1]
    return get_language_from_request(request) == "en"


class SiteLanguageMiddleware(LocaleMiddleware):
    def process_view(self, request, view, args, kwargs):
        match = request.resolver_match
        if (match.namespace != "website" or match.url_name == "robots_txt"
                or request.method not in ("GET", "HEAD")):
            return None
        query = request.GET.copy()
        choice = query.pop("lang", [""])[-1]
        if choice in ("tr", "en", "ar"):
            path = request.path[3:] if request.LANGUAGE_CODE in ("en", "ar") else request.path
            target = ("/" + choice if choice != "tr" else "") + path
            response = HttpResponseRedirect(target + ("?" + query.urlencode() if query else ""))
            response.set_cookie("site_language", choice, max_age=31536000, httponly=True,
                                secure=request.is_secure(), samesite="Lax")
            patch_cache_control(response, private=True, no_store=True)
            return response
        if request.LANGUAGE_CODE in ("en", "ar") or is_crawler(request):
            return None
        request.language_negotiated = True
        saved = request.COOKIES.get("site_language")
        if saved == "ar":
            response = HttpResponseRedirect("/ar" + request.get_full_path())
            patch_cache_control(response, private=True, no_store=True)
            return response
        if saved == "en" or (not saved and "Accept-Language" in request.headers and prefers_english(request)):
            response = HttpResponseRedirect("/en" + request.get_full_path())
            patch_cache_control(response, private=True, no_store=True)
            return response

    def process_response(self, request, response):
        if getattr(request, "language_negotiated", False):
            patch_cache_control(response, private=True)
            patch_vary_headers(response, ["Cookie", "Accept-Language", "CF-IPCountry"])
        return super().process_response(request, response)
