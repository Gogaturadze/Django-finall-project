from django.urls import path
from .views import favorites_page, add_to_favorites, remove_from_favorites

urlpatterns = [
    path("", favorites_page, name="favorites"),
    path("add/<int:product_id>/", add_to_favorites, name="add_to_favorites"),
    path("remove/<int:product_id>/", remove_from_favorites, name="remove_from_favorites"),
]