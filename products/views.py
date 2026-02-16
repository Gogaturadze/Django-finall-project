from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, ProductSpecification, Category, Review, Comment
from favorites.models import Favorite
from django.db.models import Avg, Count


def product_list(request):
    products = Product.objects.select_related('category').all()

    # Get favorite product IDs for the logged-in user
    if request.user.is_authenticated:
        favorite_ids = Favorite.objects.filter(
            user=request.user
        ).values_list("product_id", flat=True)
    else:
        favorite_ids = []

    return render(request, 'products/product_list.html', {
        'products': products,
        'favorite_ids': favorite_ids
    })
# categories views

def category_products(request, category_slug):
    category = get_object_or_404(Category, slug=category_slug)
    products = Product.objects.filter(category=category)

    if request.user.is_authenticated:
        favorite_ids = Favorite.objects.filter(
            user=request.user
        ).values_list("product_id", flat=True)
    else:
        favorite_ids = []

    return render(request, "products/category_products.html", {
        "category": category,
        "products": products,
        "favorite_ids": favorite_ids
    })

# product detail view
def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)

    # Specs
    try:
        specs = product.productspecification
    except ProductSpecification.DoesNotExist:
        specs = None

    # Load reviews + comments
    reviews = product.reviews.all().order_by("-created_at")
    comments = product.comments.all().order_by("-created_at")

    # Average rating
    avg_rating = product.reviews.aggregate(Avg("rating"))["rating__avg"] or 0
    avg_rating = round(avg_rating, 1)

    if request.method == "POST":
        form_type = request.POST.get("type")

        # Add review
        if form_type == "review":
            Review.objects.create(
                user=request.user,
                product=product,
                rating=request.POST.get("rating"),
                comment=request.POST.get("review_text")
            )
            return redirect("product_detail", pk=pk)

        # Add comment
        if form_type == "comment":
            Comment.objects.create(
                user=request.user,
                product=product,
                text=request.POST.get("comment_text")
            )
            return redirect("product_detail", pk=pk)

    return render(request, "products/product_detail.html", {
        "product": product,
        "specs": specs,
        "reviews": reviews,
        "comments": comments,
        "avg_rating": avg_rating,
        "review_count": reviews.count(),
    })
