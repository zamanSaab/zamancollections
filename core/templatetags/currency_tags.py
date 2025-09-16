from django import template
from decimal import Decimal

register = template.Library()

@register.filter(is_safe=True)
def currency(value, symbol='Rs'):
    """Format a numeric value as Pakistani Rupees with thousands separator.

    Usage: {{ value|currency }} -> Rs 1,234
    """
    try:
        if value is None:
            return ''
        # Convert Decimal to int/float safely
        val = Decimal(value)
    except Exception:
        return value

    # Format with thousands separator, no currency decimals for simplicity
    q = int(val.quantize(Decimal('1')))
    formatted = f"{q:,}"
    return f"{symbol} {formatted}"
