from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from accounts.forms import ProfileForm, SignUpForm
from accounts.models import get_profile


def signup(request):
    """US-01: a new student creates an account and is logged in immediately."""
    if request.user.is_authenticated:
        return redirect("dashboard")
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"Welcome, {user.username}! Start by adding your subjects.")
            return redirect("subject_list")
    else:
        form = SignUpForm()
    return render(request, "accounts/signup.html", {"form": form})


@login_required
def settings_view(request):
    """US-11: the student sets a personal WIP limit and weekly capacity."""
    profile = get_profile(request.user)
    if request.method == "POST":
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Your settings were saved.")
            return redirect("settings")
    else:
        form = ProfileForm(instance=profile)
    return render(request, "accounts/settings.html", {"form": form})
