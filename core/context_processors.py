from cart.models import CartItem
from favorites.models import Favorite

def navbar_counts(request):
    if request.user.is_authenticated:
        cart_count = CartItem.objects.filter(user=request.user).count()
        favorite_count = Favorite.objects.filter(user=request.user).count()
    else:
        cart_count = 0
        favorite_count = 0

    return {
        "cart_count": cart_count,
        "favorite_count": favorite_count,
    }
