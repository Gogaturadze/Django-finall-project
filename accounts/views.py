from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

from .forms import RegisterForm, ProfileForm
from .models import Profile
from checkout.models import Order


# REGISTER
def register(request):
    if request.method == "POST":
        user_form = RegisterForm(request.POST)
        profile_form = ProfileForm(request.POST, request.FILES)

        if user_form.is_valid() and profile_form.is_valid():
            # Create user
            user = User.objects.create_user(
                username=user_form.cleaned_data["username"],
                email=user_form.cleaned_data["email"],
                password=user_form.cleaned_data["password"]
            )

            # Create profile
            profile = profile_form.save(commit=False)
            profile.user = user
            profile.save()

            login(request, user)
            return redirect("home")

    else:
        user_form = RegisterForm()
        profile_form = ProfileForm()

    return render(request, "accounts/register.html", {
        "user_form": user_form,
        "profile_form": profile_form
    })


# LOGIN
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect("home")

        return render(request, "accounts/login.html", {
            "error": "Invalid username or password"
        })

    return render(request, "accounts/login.html")


# LOGOUT
def logout_view(request):
    logout(request)
    return redirect("login")


# PROFILE PAGE
@login_required
def profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    orders = Order.objects.filter(user=request.user).order_by("-created_at")

    if request.method == "POST":
        form_type = request.POST.get("form_type")

        # Avatar upload
        if form_type == "avatar" and "avatar" in request.FILES:
            profile.avatar = request.FILES["avatar"]
            profile.save()
            return redirect("profile")

        # Edit contact/address
        if form_type == "profile":
            profile.phone = request.POST.get("phone", "")
            profile.address = request.POST.get("address", "")
            profile.zipcode = request.POST.get("zipcode", "")
            profile.save()
            return redirect("profile")

    return render(request, "accounts/profile.html", {
        "profile": profile,
        "orders": orders,
    })


# ORDER DETAIL
@login_required
def order_detail(request, order_id):
    order = Order.objects.get(id=order_id, user=request.user)
    return render(request, "accounts/order_detail.html", {"order": order})
