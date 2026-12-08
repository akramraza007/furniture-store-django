from django.contrib.auth import get_user_model
from django.contrib.auth.backends import ModelBackend


class EmailBackend(ModelBackend):
    """Authenticate using an email address and password."""

    def authenticate(self, request, username=None, password=None, **kwargs):
        email = kwargs.get("email") or username
        if not email or password is None:
            return None

        UserModel = get_user_model()
        matching_users = UserModel._default_manager.filter(email__iexact=email)

        if not matching_users.exists():
            # Perform a password hash to reduce timing differences for unknown emails.
            UserModel().set_password(password)
            return None

        for user in matching_users:
            if user.check_password(password) and self.user_can_authenticate(user):
                return user
        return None
