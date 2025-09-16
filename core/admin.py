from django.contrib import admin
from .models import (
    BusinessConfig, Category, Brand, Product,
    ProductImage, ProductVariant, Cart, CartItem
)
from .models import Announcement

@admin.register(BusinessConfig)
class BusinessConfigAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone']
    readonly_fields = ['id']

    def has_add_permission(self, request):
        # Prevent creating multiple instances
        return not BusinessConfig.objects.exists()

    def has_delete_permission(self, request, obj=None):
        # Prevent deleting the only instance
        return False

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'parent']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']
    list_filter = ['parent']

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1

class ProductVariantInline(admin.TabularInline):
    model = ProductVariant
    extra = 1

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'brand', 'price', 'stock', 'available']
    list_filter = ['category', 'brand', 'available']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    inlines = [ProductImageInline, ProductVariantInline]

class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0
    readonly_fields = ['subtotal']

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['id', 'created', 'updated', 'total']
    readonly_fields = ['total']
    inlines = [CartItemInline]


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ['title', 'start_date', 'end_date', 'is_active', 'priority']
    list_filter = ['is_active']
    search_fields = ['title', 'message']
    ordering = ['-priority', '-start_date']
