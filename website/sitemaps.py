from .articles import ARTICLE_GROUPS
from django.contrib.sitemaps import Sitemap
from django.urls import reverse


class StaticViewSitemap(Sitemap):
    i18n = True
    alternates = True
    changefreq = "monthly"
    priority = 0.8

    protocol = "https"

    def get_domain(self, site=None):
        return "enginkorkmazer.com"

    def items(self):
        return [
            "website:home",
            "website:about",
            "website:expertise",
            "website:patient_info",
            "website:contact",

            *[name for _, articles in ARTICLE_GROUPS for name, _, _ in articles],
        ]

    def location(self, item):
        return reverse(item)

    def priority(self, item):
        if item == "website:home":
            return 1.0
        return 0.8
