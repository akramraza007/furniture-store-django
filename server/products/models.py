
from django.conf import settings
from django.db import models


class UserProfile(models.Model):
    """Additional customer details linked to Django's secure user account."""

    GENDER_CHOICES = [
        ("Male", "Male"),
        ("Female", "Female"),
        ("Other", "Other"),
        ("Prefer not to say", "Prefer not to say"),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile",
    )

    contact = models.CharField(max_length=20, blank=True)

    gender = models.CharField(
        max_length=20,
        choices=GENDER_CHOICES,
        blank=True,
    )

    class Meta:
        ordering = ["user__date_joined", "user__username"]
        verbose_name = "user profile"
        verbose_name_plural = "user profiles"

    def __str__(self):
        return (
            self.user.get_full_name()
            or self.user.email
            or self.user.username
        )


class ContactMessage(models.Model):
    name = models.CharField(
        max_length=100,
        db_column="Name",
    )

    email = models.EmailField(
        db_column="Email",
    )

    message = models.TextField(
        db_column="Message",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        null=True,
    )

    class Meta:
        db_table = "contactdata"
        ordering = ["-created_at", "-pk"]
        verbose_name = "contact message"
        verbose_name_plural = "contact messages"

    def __str__(self):
        return f"Message from {self.name} ({self.email})"
