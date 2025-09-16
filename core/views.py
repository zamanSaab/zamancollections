from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Q
from django.utils import timezone
from .models import (
    BusinessConfig, Category, Brand, Product,
    ProductImage, ProductVariant, Cart, CartItem, Announcement
)

def home(request):
    """Homepage view."""
    categories = Category.objects.filter(parent__isnull=True).prefetch_related('subcategories')
    featured_products = Product.objects.filter(available=True)[:8]
    now = timezone.now()
    announcements = Announcement.objects.filter(
        is_active=True,
        start_date__lte=now
    ).filter(Q(end_date__gte=now) | Q(end_date__isnull=True)).order_by('-priority', '-start_date')
    # import pdb; pdb.set_trace()
    return render(request, 'core/home.html', {
        'categories': categories,
        'featured_products': featured_products,
        'announcements': announcements,
    })

def product_list(request):
    """Product list view with filtering."""
    products = Product.objects.filter(available=True)
    query = request.GET.get('q')
    category = request.GET.get('category')
    brand = request.GET.get('brand')
    
    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query) |
            Q(category__name__icontains=query) |
            Q(brand__name__icontains=query)
        )
    if category:
        products = products.filter(category__slug=category)
    if brand:
        products = products.filter(brand__slug=brand)
    
    return render(request, 'core/product_list.html', {
        'products': products,
        'categories': Category.objects.all(),
        'brands': Brand.objects.all(),
    })

def product_detail(request, slug):
    """Product detail view."""
    product = get_object_or_404(Product, slug=slug, available=True)
    return render(request, 'core/product_detail.html', {
        'product': product
    })

def category_products(request, slug):
    """View products by category, show sub-categories if any."""
    category = get_object_or_404(Category, slug=slug)
    products = Product.objects.filter(category=category, available=True)
    subcategories = category.subcategories.all()
    return render(request, 'core/category_products.html', {
        'category': category,
        'products': products,
        'subcategories': subcategories,
    })

def brand_products(request, slug):
    """View products by brand."""
    brand = get_object_or_404(Brand, slug=slug)
    products = Product.objects.filter(brand=brand, available=True)
    return render(request, 'core/brand_products.html', {
        'brand': brand,
        'products': products
    })

def _get_or_create_cart(request):
    """Helper function to get or create a cart."""
    cart_id = request.session.get('cart_id')
    if cart_id:
        cart = Cart.objects.filter(id=cart_id).first()
        if cart:
            return cart
    cart = Cart.objects.create()
    request.session['cart_id'] = cart.id
    return cart

def cart_detail(request):
    """Shopping cart detail view."""
    cart = _get_or_create_cart(request)
    return render(request, 'core/cart.html', {
        'cart': cart
    })

def cart_add(request, product_id):
    """Add item to cart."""
    if request.method == 'POST':
        product = get_object_or_404(Product, id=product_id, available=True)
        variant_id = request.POST.get('variant')
        quantity = int(request.POST.get('quantity', 1))
        
        cart = _get_or_create_cart(request)
        variant = None
        if variant_id:
            variant = get_object_or_404(ProductVariant, id=variant_id, product=product)
        
        # Check if item already exists
        cart_item = CartItem.objects.filter(
            cart=cart, 
            product=product,
            variant=variant
        ).first()
        
        if cart_item:
            cart_item.quantity += quantity
            cart_item.save()
        else:
            CartItem.objects.create(
                cart=cart,
                product=product,
                variant=variant,
                quantity=quantity
            )
        
        messages.success(request, 'Product added to cart.')
        return redirect('core:cart')
    
    return redirect('core:product_list')

def cart_remove(request, item_id):
    """Remove item from cart."""
    item = get_object_or_404(CartItem, id=item_id)
    item.delete()
    messages.success(request, 'Product removed from cart.')
    return redirect('core:cart')
