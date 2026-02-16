from django.db import models
from django.contrib.auth.models import User
from products.models import Product

class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    # def subtotal(self):
    #     return self.product.current_price * self.quantity
    def subtotal(self):
        return self.product.current_price * self.quantity

    def __str__(self):
        return f"{self.product.title} x {self.quantity}"
