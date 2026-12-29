from django import template
from decimal import Decimal

register = template.Library()

@register.filter
def duration_format(duration):
    if duration is None:
        return "Not specified"
    days = duration.days
    hours = duration.seconds // 3600
    minutes = (duration.seconds % 3600) // 60
    parts = []
    if days > 0:
        parts.append(f"{days} day{'s' if days != 1 else ''}")
    if hours > 0:
        parts.append(f"{hours} hour{'s' if hours != 1 else ''}")
    if minutes > 0:
        parts.append(f"{minutes} minute{'s' if minutes != 1 else ''}")
    if not parts:
        return "Not specified"
    final = " ".join(parts)
    return final

@register.filter
def servings_format(servings):
    if servings is None:
        return "Not specified"
    return str(Decimal(servings).normalize())
