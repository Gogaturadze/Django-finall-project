from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.models import User
from .forms import RegisterForm, ProfileForm
from django.contrib.auth.decorators import login_required
from checkout.models import Order
from .models import Profile



# register
def register(request):
    if request.method == "POST":
        user_form = RegisterForm(request.POST)
        profile_form = ProfileForm(request.POST, request.FILES)

        if user_form.is_valid() and profile_form.is_valid():
            user = User.objects.create_user(
                username=user_form.cleaned_data['username'],
                email=user_form.cleaned_data['email'],
                password=user_form.cleaned_data['password']
            )

            profile = profile_form.save(commit=False)
            profile.user = user
            profile.save()

            login(request, user)
            return redirect('home')

    else:
        user_form = RegisterForm()
        profile_form = ProfileForm()

    return render(request, 'accounts/register.html', {
        'user_form': user_form,
        'profile_form': profile_form
    })


# login
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect("home")  # redirect anywhere you want
        else:
            return render(request, "accounts/login.html", {
                "error": "Invalid username or password"
            })

    return render(request, "accounts/login.html")

# logout

def logout_view(request):
    logout(request)
    return redirect("login")

# profile page

# @login_required
# def profile(request):
#     profile = request.user.profile
#     return render(request, "accounts/profile.html", {
#         "user": request.user,
#         "profile": profile
#     })
@login_required
def profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    orders = Order.objects.filter(user=request.user).order_by("-created_at")

    if request.method == "POST":
        form_type = request.POST.get("form_type")

        # Avatar upload
        if form_type == "avatar":
            if "avatar" in request.FILES:
                profile.avatar = request.FILES["avatar"]
                profile.save()
            return redirect("profile")

        # Edit contact/address form
        if form_type == "profile":
            profile.phone = request.POST.get("phone")
            profile.address = request.POST.get("address")
            profile.zipcode = request.POST.get("zipcode")
            profile.save()
            return redirect("profile")

    return render(request, "accounts/profile.html", {
        "profile": profile,
        "orders": orders,
    })



@login_required
def order_detail(request, order_id):
    order = Order.objects.get(id=order_id, user=request.user)
    return render(request, "accounts/order_detail.html", {"order": order})

