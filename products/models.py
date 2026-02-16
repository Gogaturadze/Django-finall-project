from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name


# class Product(models.Model):
#     category = models.ForeignKey(Category, on_delete=models.CASCADE)
#
#     title = models.CharField(max_length=200)
#
#     current_price = models.DecimalField(max_digits=10, decimal_places=2)
#     previous_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
#
#     image = models.ImageField(upload_to='products/')
#     created_at = models.DateTimeField(auto_now_add=True)
#
#     def __str__(self):
#         return self.title

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    title = models.CharField(max_length=200)

    current_price = models.DecimalField(max_digits=10, decimal_places=2)
    previous_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)

    image = models.ImageField(upload_to='products/')
    created_at = models.DateTimeField(auto_now_add=True)

    stock = models.PositiveIntegerField(default=0)  # ⭐ NEW FIELD

    def __str__(self):
        return self.title

class ProductSpecification(models.Model):
    product = models.OneToOneField(Product, on_delete=models.CASCADE)

    colors = models.CharField(max_length=200)
    storage = models.CharField(max_length=50)
    screen_size = models.CharField(max_length=50)

    cpu = models.CharField(max_length=100)
    cores = models.IntegerField()

    main_camera = models.CharField(max_length=100)
    second_camera = models.CharField(max_length=100, blank=True, null=True)
    third_camera = models.CharField(max_length=100, blank=True, null=True)
    selfie_camera = models.CharField(max_length=100)

    battery = models.CharField(max_length=100)

    def __str__(self):
        return f"Specs for {self.product.title}"


# review
class Review(models.Model):
    RATING_CHOICES = [
        (5, "Excellent"),
        (4, "Good"),
        (3, "Average"),
        (2, "Poor"),
        (1, "Very Poor"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey("Product", on_delete=models.CASCADE, related_name="reviews")
    rating = models.IntegerField(choices=RATING_CHOICES)
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.product.title} - {self.rating} stars"

class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey("Product", on_delete=models.CASCADE, related_name="comments")
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comment by {self.user.username}"
