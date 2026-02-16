from django.shortcuts import render, redirect
from .models import Favorite

def add_to_favorites(request, product_id):
    if not request.user.is_authenticated:
        return redirect("login")

    Favorite.objects.get_or_create(
        user=request.user,
        product_id=product_id
    )
    return redirect("favorites")

def favorites(request):
    items = Favorite.objects.filter(user=request.user)
    return render(request, "favorites/favorites.html", {"items": items})

def remove_from_favorites(request, product_id):
    Favorite.objects.filter(
        user=request.user,
        product_id=product_id
    ).delete()

    return redirect(request.META.get("HTTP_REFERER", "favorites"))


def favorites_page(request):
    items = Favorite.objects.filter(user=request.user)
    return render(request, "favorites/favorites.html", {"items": items})