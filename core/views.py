from django.shortcuts import render
from products.models import Product
from favorites.models import Favorite



# def home(request):
#     return render(request, 'core/home.html')
# def home(request):
#     products = Product.objects.all()[:12]  # show first 12 products on home page
#     return render(request, 'core/home.html', {
#         'products': products
#     })
def home(request):
    products = Product.objects.all()[:8]

    if request.user.is_authenticated:
        favorite_ids = Favorite.objects.filter(
            user=request.user
        ).values_list("product_id", flat=True)
    else:
        favorite_ids = []

    return render(request, "core/home.html", {
        "products": products,
        "favorite_ids": favorite_ids
    })

# def search(request):
#     query = request.GET.get('q', '')
#     results = []
#
#     if query:
#         results = Product.objects.filter(title__icontains=query)
#
#     return render(request, 'core/search.html', {
#         'query': query,
#         'results': results
#     })
def search(request):
    query = request.GET.get('q', '').strip()

    if query:
        results = Product.objects.filter(title__icontains=query)
    else:
        results = []

    # favorites support
    if request.user.is_authenticated:
        favorite_ids = Favorite.objects.filter(
            user=request.user
        ).values_list("product_id", flat=True)
    else:
        favorite_ids = []

    return render(request, 'core/search.html', {
        'query': query,
        'results': results,
        'favorite_ids': favorite_ids
    })

def about(request):
    return render(request, 'core/about.html')

def contact(request):
    return render(request, 'core/contact.html')