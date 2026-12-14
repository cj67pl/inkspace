from django.contrib.auth.models import AbstractUser
from django.db import models


class AdminUser(AbstractUser):
    """
    The artist (and any trusted staff) who can log into the dashboard.
    Clients never get accounts in v1; they use booking reference + token.
    """

    email = models.EmailField("email address", unique=True)
    display_name = models.CharField(max_length=100, blank=True)

    REQUIRED_FIELDS = ["email"]

    class Meta:
        verbose_name = "admin user"
        verbose_name_plural = "admin users"

    def __str__(self):
        return self.display_name or self.username