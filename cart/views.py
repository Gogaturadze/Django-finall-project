from django.shortcuts import render, redirect
from .models import CartItem
from products.models import Product
from django.contrib import messages

# def add_to_cart(request, product_id):
#     if not request.user.is_authenticated:
#         return redirect("login")
#
#     item, created = CartItem.objects.get_or_create(
#         user=request.user,
#         product_id=product_id
#     )
#     if not created:
#         item.quantity += 1
#         item.save()
#
#     return redirect("cart")
def add_to_cart(request, product_id):
    if not request.user.is_authenticated:
        return redirect("login")

    product = Product.objects.get(id=product_id)

    # Block adding if out of stock
    if product.stock == 0:
        messages.error(request, "This product is out of stock.")
        return redirect("product_detail", pk=product.id)

    item, created = CartItem.objects.get_or_create(
        user=request.user,
        product=product
    )

    if not created:
        if item.quantity >= product.stock:
            messages.error(request, "You cannot add more than available stock.")
            return redirect("product_detail", pk=product.id)

        item.quantity += 1
        item.save()
    else:
        item.quantity = 1
        item.save()

    return redirect("cart")


def cart(request):
    items = CartItem.objects.filter(user=request.user)
    total = sum(item.subtotal() for item in items)
    return render(request, "cart/cart.html", {"items": items, "total": total})

def remove_from_cart(request, item_id):
    CartItem.objects.filter(id=item_id, user=request.user).delete()
    return redirect("cart")

# def update_cart(request, item_id):
#     if request.method == "POST":
#         quantity = int(request.POST.get("quantity"))
#         item = CartItem.objects.get(id=item_id, user=request.user)
#         item.quantity = quantity
#         item.save()
#     return redirect("cart")
def update_cart(request, item_id):
    if request.method == "POST":
        quantity = int(request.POST.get("quantity"))
        item = CartItem.objects.get(id=item_id, user=request.user)

        # ⭐ Prevent exceeding stock
        if quantity > item.product.stock:
            messages.error(request, "Not enough stock available.")
            return redirect("cart")

        item.quantity = quantity
        item.save()

    return redirect("cart")

