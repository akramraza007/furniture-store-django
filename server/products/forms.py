from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password

from .models import ContactMessage, UserProfile

User = get_user_model()


class RegistrationForm(forms.Form):
    name = forms.CharField(max_length=100, label="Full name")
    email = forms.EmailField(max_length=150, label="Email address")
    contact = forms.CharField(max_length=20, label="Contact number")
    gender = forms.ChoiceField(
        choices=[("", "Select an option"), *UserProfile.GENDER_CHOICES],
        required=False,
    )
    password = forms.CharField(
        label="Password",
        strip=False,
        widget=forms.PasswordInput,
        help_text="Use a strong password with at least 8 characters.",
    )
    confirm_password = forms.CharField(
        label="Confirm password",
        strip=False,
        widget=forms.PasswordInput,
    )

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exists() or User.objects.filter(username__iexact=email).exists():
            raise forms.ValidationError("An account with this email already exists.")
        return email

    def clean_contact(self):
        contact = self.cleaned_data["contact"].strip()
        if not contact:
            raise forms.ValidationError("Enter a contact number.")
        return contact

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password:
            validate_password(password)

        if password and confirm_password and password != confirm_password:
            self.add_error("confirm_password", "The passwords do not match.")

        return cleaned_data

    def save(self):
        """Create a Django account and its related customer profile."""
        if not self.is_valid():
            raise ValueError("RegistrationForm must be valid before it can be saved.")

        email = self.cleaned_data["email"]
        user = User.objects.create_user(
            username=email,
            email=email,
            password=self.cleaned_data["password"],
            first_name=self.cleaned_data["name"],
        )
        UserProfile.objects.create(
            user=user,
            contact=self.cleaned_data["contact"],
            gender=self.cleaned_data.get("gender", ""),
        )
        return user


class EmailLoginForm(forms.Form):
    email = forms.EmailField(label="Email address", max_length=254)
    password = forms.CharField(
        label="Password",
        strip=False,
        widget=forms.PasswordInput,
    )

    def clean_email(self):
        return self.cleaned_data["email"].strip().lower()


class UserProfileUpdateForm(forms.Form):
    name = forms.CharField(max_length=100, label="Full name")
    email = forms.EmailField(max_length=150, label="Email address")
    contact = forms.CharField(max_length=20, label="Contact number")
    gender = forms.ChoiceField(
        choices=[("", "Select an option"), *UserProfile.GENDER_CHOICES],
        required=False,
    )

    def __init__(self, *args, profile, **kwargs):
        self.profile = profile
        if not args and "data" not in kwargs:
            kwargs["initial"] = {
                "name": profile.user.first_name,
                "email": profile.user.email,
                "contact": profile.contact,
                "gender": profile.gender,
            }
        super().__init__(*args, **kwargs)

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        duplicate_email = User.objects.filter(email__iexact=email).exclude(
            pk=self.profile.user_id
        )
        duplicate_username = User.objects.filter(username__iexact=email).exclude(
            pk=self.profile.user_id
        )
        if duplicate_email.exists() or duplicate_username.exists():
            raise forms.ValidationError("Another account already uses this email.")
        return email

    def save(self):
        if not self.is_valid():
            raise ValueError("UserProfileUpdateForm must be valid before it can be saved.")

        user = self.profile.user
        user.first_name = self.cleaned_data["name"]
        user.email = self.cleaned_data["email"]
        user.username = self.cleaned_data["email"]
        user.save(update_fields=["first_name", "email", "username"])

        self.profile.contact = self.cleaned_data["contact"]
        self.profile.gender = self.cleaned_data.get("gender", "")
        self.profile.save(update_fields=["contact", "gender"])
        return self.profile


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"autocomplete": "name"}),
            "email": forms.EmailInput(attrs={"autocomplete": "email"}),
            "message": forms.Textarea(attrs={"rows": 5}),
        }


class ContactMessageUpdateForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "message"]
        widgets = {"message": forms.Textarea(attrs={"rows": 5})}
