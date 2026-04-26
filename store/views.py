from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.db.models import Q

from .models import Product, Cart, CartItem, Order, Wishlist, Review
from .forms import SignupForm


# ================= HOME + SEARCH =================
def home(request):
    query = request.GET.get('q')

    if query:
        products = Product.objects.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )
    else:
        products = Product.objects.all()

    return render(request, "home.html", {"products": products})


# ================= AUTH =================
def signup_view(request):
    form = SignupForm(request.POST or None)

    if form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('home')

    return render(request, "signup.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(username=username, password=password)

        if user:
            login(request, user)
            return redirect("home")

    return render(request, "login.html")


@login_required
def logout_view(request):
    logout(request)
    return redirect("home")


# ================= PRODUCT DETAIL + REVIEWS =================
def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    reviews = product.reviews.all().order_by('-created_at')

    return render(request, "product_detail.html", {
        "product": product,
        "reviews": reviews
    })


@login_required
def add_review(request, id):
    product = get_object_or_404(Product, id=id)

    if request.method == "POST":
        rating = int(request.POST.get("rating"))
        comment = request.POST.get("comment")

        Review.objects.update_or_create(
            product=product,
            user=request.user,
            defaults={
                "rating": rating,
                "comment": comment
            }
        )

    return redirect("product_detail", id=id)


# ================= CART =================
@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    size = request.POST.get("size")  # 👕 GET SIZE FROM FORM

    cart, _ = Cart.objects.get_or_create(user=request.user)

    item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        size=size   # 👕 STORE SIZE
    )

    if not created:
        item.quantity += 1

    item.save()
    return redirect("cart")


@login_required
def cart_view(request):
    cart = Cart.objects.filter(user=request.user).first()

    if not cart:
        return render(request, "cart.html", {"items": [], "total": 0})

    items = CartItem.objects.filter(cart=cart)

    # 💸 USE DISCOUNTED PRICE
    total = sum(i.product.discounted_price() * i.quantity for i in items)

    return render(request, "cart.html", {
        "items": items,
        "total": total
    })


@login_required
def increase_quantity(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    item.quantity += 1
    item.save()
    return redirect("cart")


@login_required
def decrease_quantity(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)

    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()

    return redirect("cart")


# ================= PAYMENT =================
@login_required
def payment_page(request):
    cart = Cart.objects.filter(user=request.user).first()

    if not cart:
        return redirect("cart")

    items = CartItem.objects.filter(cart=cart)

    if not items:
        return redirect("cart")

    # 💸 USE DISCOUNTED PRICE
    total = sum(i.product.discounted_price() * i.quantity for i in items)

    if request.method == "POST":
        payment_method = request.POST.get("payment")

        Order.objects.create(
            user=request.user,
            total_price=total,
            payment_method=payment_method
        )

        items.delete()

        return render(request, "success.html", {"total": total})

    return render(request, "payment.html", {
        "items": items,
        "total": total
    })


@login_required
def success_page(request):
    return render(request, "success.html")


# ================= WISHLIST =================
@login_required
def wishlist_view(request):
    items = Wishlist.objects.filter(user=request.user)
    return render(request, "wishlist.html", {"items": items})


@login_required
def add_to_wishlist(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    Wishlist.objects.get_or_create(
        user=request.user,
        product=product
    )

    return redirect("home")