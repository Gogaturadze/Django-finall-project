from django.contrib import admin
from .models import Category, Product, ProductSpecification

admin.site.register(Category)
# admin.site.register(Product)
admin.site.register(ProductSpecification)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'current_price', 'stock')
    list_editable = ('stock',)