from django.contrib import admin
from .models import Product, Cart, CartItem, Order, Wishlist, Review, ProductImage


# 🖼️ INLINE MULTIPLE IMAGES
class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 3


# 🛒 PRODUCT ADMIN
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'average_rating']
    search_fields = ['name']
    inlines = [ProductImageInline]


# ⭐ REVIEW ADMIN
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['product', 'user', 'rating', 'created_at']
    list_filter = ['rating', 'created_at']
    search_fields = ['product__name', 'user__username']


# 🛒 CART ITEM INLINE
class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 1


# 🛒 CART ADMIN
class CartAdmin(admin.ModelAdmin):
    list_display = ['user']
    inlines = [CartItemInline]


# 📦 ORDER ADMIN
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'total_price', 'payment_method', 'created_at']
    list_filter = ['payment_method', 'created_at']
    search_fields = ['user__username']


# ❤️ WISHLIST ADMIN
class WishlistAdmin(admin.ModelAdmin):
    list_display = ['user', 'product']
    search_fields = ['user__username', 'product__name']


# 📦 CART ITEM ADMIN (OPTIONAL VIEW)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ['cart', 'product', 'quantity']


# 🖼️ PRODUCT IMAGE ADMIN (OPTIONAL)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ['product', 'image']


# ✅ REGISTER ALL
admin.site.register(Product, ProductAdmin)
admin.site.register(Cart, CartAdmin)
admin.site.register(CartItem, CartItemAdmin)
admin.site.register(Order, OrderAdmin)
admin.site.register(Wishlist, WishlistAdmin)
admin.site.register(Review, ReviewAdmin)
admin.site.register(ProductImage, ProductImageAdmin)