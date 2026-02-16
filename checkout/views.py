from decimal import Decimal
from cart.models import CartItem
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import Order, OrderItem


# SHIPPING PAGE
@login_required
def shipping(request):
    if request.method == "POST":
        shipping_method = request.POST.get("shipping_method", "free")

        if shipping_method == "free":
            request.session["shipping_method"] = "Free"
            request.session["shipping_cost"] = "0"
        else:
            request.session["shipping_method"] = "Express"
            request.session["shipping_cost"] = "8.50"

        return redirect("checkout")

    return render(request, "checkout/shipping.html")



# PAYMENT PAGE
@login_required
@login_required
def checkout_page(request):
    profile = request.user.profile
    items = CartItem.objects.filter(user=request.user)

    subtotal = sum(item.subtotal() for item in items)
    tax = (subtotal * Decimal("0.18")).quantize(Decimal("0.01"))
    shipping_cost = Decimal(request.session.get("shipping_cost", "0"))
    shipping_method = request.session.get("shipping_method", "Free")

    total = subtotal + tax + shipping_cost

    if request.method == "POST":
        # Create order
        order = Order.objects.create(
            user=request.user,
            total=total
        )

        # Create order items
        for item in items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.current_price
            )

        # ⭐ REDUCE STOCK HERE
        for item in items:
            product = item.product
            product.stock -= item.quantity
            if product.stock < 0:
                product.stock = 0
            product.save()

        # Clear cart
        items.delete()

        return redirect("success")

    return render(request, "checkout/checkout.html", {
        "profile": profile,
        "items": items,
        "subtotal": subtotal,
        "tax": tax,
        "shipping_cost": shipping_cost,
        "shipping_method": shipping_method,
        "total": total,
    })




# SUCCESS PAGE
@login_required
def success(request):
    return render(request, "checkout/success.html")
