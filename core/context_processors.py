from .models import BusinessConfig, Cart, Category

def business_config(request):
    """Context processor to add business configuration and categories to all templates."""
    try:
        config = BusinessConfig.objects.first()
    except BusinessConfig.DoesNotExist:
        config = None

    # Top-level categories (no parent), prefetch sub-categories
    all_categories = Category.objects.filter(parent__isnull=True).prefetch_related('subcategories')

    return {
        'business_config': config,
        'all_categories': all_categories,
    }

def cart_context(request):
    """Context processor to add cart information to all templates."""
    try:
        cart_id = request.session.get('cart_id')
        if cart_id:
            cart = Cart.objects.get(id=cart_id)
            cart_count = sum(item.quantity for item in cart.items.all())
        else:
            cart_count = 0
    except (Cart.DoesNotExist, AttributeError):
        cart_count = 0
    
    return {
        'cart_count': cart_count
    }