from django import template
from website.language import localize_text

register = template.Library()
register.simple_tag(localize_text)
