from django.urls import path

from . import views
from .views import product_list, product_detail, category_products

# urlpatterns = [
#     path('', product_list, name='product_list'),
#     # path('<int:pk>/', product_detail, name='product_detail'),
#     path('products/<slug:slug>/', views.product_detail, name='product_detail'),
#     path("category/<slug:category_slug>/", category_products, name="category_products"),
# ]

urlpatterns = [
    path('', product_list, name='product_list'),
    path('<int:pk>/', product_detail, name='product_detail'),
    path("category/<slug:category_slug>/", category_products, name="category_products"),
]

