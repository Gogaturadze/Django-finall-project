from django.urls import path
from .views import shipping, checkout_page, success

urlpatterns = [
    path("shipping/", shipping, name="shipping"),
    path("payment/", checkout_page, name="checkout"),
    path("success/", success, name="success"),
]


