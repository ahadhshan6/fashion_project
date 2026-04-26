from django.urls import path
from . import views

urlpatterns = [

    # ================= HOME =================
    path('', views.home, name="home"),

    # ================= AUTH =================
    path('signup/', views.signup_view, name="signup"),
    path('login/', views.login_view, name="login"),
    path('logout/', views.logout_view, name="logout"),

    # ================= PRODUCT =================
    path('product/<int:id>/', views.product_detail, name='product_detail'),
    path('product/<int:id>/review/', views.add_review, name='add_review'),
    # ================= CART =================
    path('cart/', views.cart_view, name="cart"),
    path('add/<int:product_id>/', views.add_to_cart, name="add_to_cart"),

    # Quantity control
    path('increase/<int:item_id>/', views.increase_quantity, name="increase_quantity"),
    path('decrease/<int:item_id>/', views.decrease_quantity, name="decrease_quantity"),

    # ================= PAYMENT =================
    path('payment/', views.payment_page, name="payment"),

    # Success page after order
    path('success/', views.success_page, name="success"),

    # ================= WISHLIST =================
    path('wishlist/', views.wishlist_view, name="wishlist"),
    path('wishlist/add/<int:product_id>/', views.add_to_wishlist, name="add_to_wishlist"),
]