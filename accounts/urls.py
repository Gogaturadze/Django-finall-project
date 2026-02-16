from django.urls import path
from .views import register, login_view, logout_view, profile, order_detail

urlpatterns = [
    path('register/', register, name='register'),
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),
    path("profile/", profile, name="profile"),
    path("orders/<int:order_id>/", order_detail, name="order_detail"),
]
