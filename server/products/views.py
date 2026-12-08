from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .forms import (
    ContactForm,
    ContactMessageUpdateForm,
    EmailLoginForm,
    RegistrationForm,
    UserProfileUpdateForm,
)
from .models import ContactMessage, UserProfile


def welcome(request):
    return render(request, "welcome.html")


def mainpage(request):
    return render(request, "mainpage.html")


def loged(request):
    return render(request, "loged.html")


def signup(request):
    if request.user.is_authenticated:
        return redirect("mainpage")

    form = RegistrationForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Your account has been created. Please log in.")
        return redirect("login")
    return render(request, "signup.html", {"form": form})


def login(request):
    if request.user.is_authenticated:
        return redirect("mainpage")

    form = EmailLoginForm(request.POST if request.method == "POST" else None)
    next_url = request.POST.get("next") or request.GET.get("next", "")

    if request.method == "POST" and form.is_valid():
        user = authenticate(
            request,
            username=form.cleaned_data["email"],
            password=form.cleaned_data["password"],
        )
        if user is not None:
            auth_login(request, user)
            if next_url and url_has_allowed_host_and_scheme(
                next_url,
                allowed_hosts={request.get_host()},
                require_https=request.is_secure(),
            ):
                return redirect(next_url)
            return redirect("mainpage")
        messages.error(request, "The email address or password is incorrect.")

    return render(request, "login.html", {"form": form, "next": next_url})


@require_POST
def logout(request):
    auth_logout(request)
    return render(request, "logout.html")


def contact(request):
    form = ContactForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Your message has been sent. Thank you for contacting us.")
        return redirect("contact")
    return render(request, "contact.html", {"form": form})


@require_POST
def cont(request):
    """Compatibility endpoint for older forms; new forms post to contact."""
    form = ContactForm(request.POST)
    if form.is_valid():
        form.save()
        messages.success(request, "Your message has been sent.")
    else:
        messages.error(request, "Please correct the contact form and try again.")
    return redirect("contact")


staff_required = user_passes_test(lambda user: user.is_authenticated and user.is_staff, login_url="login")


@staff_required
def show(request):
    profiles = UserProfile.objects.select_related("user").all()
    return render(request, "show.html", {"x": profiles})


@staff_required
def edit(request, id):
    profile = get_object_or_404(UserProfile.objects.select_related("user"), pk=id)
    form = UserProfileUpdateForm(profile=profile)
    return render(request, "edit.html", {"x": profile, "form": form})


@staff_required
@require_POST
def encode(request, id):
    profile = get_object_or_404(UserProfile.objects.select_related("user"), pk=id)
    form = UserProfileUpdateForm(request.POST, profile=profile)
    if form.is_valid():
        form.save()
        messages.success(request, "Customer details have been updated.")
        return redirect("show")
    return render(request, "edit.html", {"x": profile, "form": form})


@staff_required
@require_POST
def dele(request, id):
    profile = get_object_or_404(UserProfile.objects.select_related("user"), pk=id)
    profile.user.delete()
    messages.success(request, "The customer account has been deleted.")
    return redirect("show")


@staff_required
def showcont(request):
    contact_messages = ContactMessage.objects.all()
    return render(request, "showcont.html", {"y": contact_messages})


@staff_required
def editcont(request, id):
    contact_message = get_object_or_404(ContactMessage, pk=id)
    form = ContactMessageUpdateForm(instance=contact_message)
    return render(request, "editcont.html", {"y": contact_message, "form": form})


@staff_required
@require_POST
def cncode(request, id):
    contact_message = get_object_or_404(ContactMessage, pk=id)
    form = ContactMessageUpdateForm(request.POST, instance=contact_message)
    if form.is_valid():
        form.save()
        messages.success(request, "The contact message has been updated.")
        return redirect("showcont")
    return render(request, "editcont.html", {"y": contact_message, "form": form})


@staff_required
@require_POST
def delec(request, id):
    contact_message = get_object_or_404(ContactMessage, pk=id)
    contact_message.delete()
    messages.success(request, "The contact message has been deleted.")
    return redirect("showcont")
