from decimal import Decimal
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product, Order, OrderItem

def home(request):
    return render(request, "shop/home.html", {"products": Product.objects.all()})

def product_detail(request, pk):
    return render(request, "shop/detail.html", {"product": get_object_or_404(Product, pk=pk)})

def add_to_cart(request, pk):
    product = get_object_or_404(Product, pk=pk)
    cart = request.session.get("cart", {})
    cart[str(pk)] = cart.get(str(pk), 0) + 1
    request.session["cart"] = cart
    messages.success(request, f"{product.name} added to cart.")
    return redirect("cart")

def remove_from_cart(request, pk):
    cart = request.session.get("cart", {})
    cart.pop(str(pk), None)
    request.session["cart"] = cart
    return redirect("cart")

def cart(request):
    cart_data = request.session.get("cart", {})
    items, total = [], Decimal("0.00")
    for pid, qty in cart_data.items():
        product = Product.objects.filter(pk=pid).first()
        if product:
            subtotal = product.price * qty
            items.append({"product": product, "quantity": qty, "subtotal": subtotal})
            total += subtotal
    return render(request, "shop/cart.html", {"items": items, "total": total})

@login_required
def checkout(request):
    cart_data = request.session.get("cart", {})
    if request.method == "POST" and cart_data:
        order = Order.objects.create(user=request.user)
        total = Decimal("0.00")
        for pid, qty in cart_data.items():
            product = Product.objects.filter(pk=pid).first()
            if product and product.stock >= qty:
                OrderItem.objects.create(order=order, product=product, quantity=qty, price=product.price)
                product.stock -= qty
                product.save()
                total += product.price * qty
        if order.items.exists():
            order.total = total
            order.save()
            request.session["cart"] = {}
            messages.success(request, f"Order #{order.pk} placed successfully.")
            return redirect("orders")
        order.delete()
        messages.error(request, "No items could be ordered. Please check stock.")
    return render(request, "shop/checkout.html")

@login_required
def orders(request):
    return render(request, "shop/orders.html", {"orders": Order.objects.filter(user=request.user).order_by("-created_at")})

from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = UserCreationForm()
    return render(request, "registration/signup.html", {"form": form})
