from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """
    Custom User model
    قابل للتوسع لاحقًا (صلاحيات، أدوار، تقارير)
    """
    phone_number = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )

    def __str__(self):
        return self.username


class Address(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='addresses'
    )
    city = models.CharField(max_length=100)
    street = models.CharField(max_length=255)
    postal_code = models.CharField(max_length=20)
    is_default = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.city} - {self.street}"


class SiteSetting(models.Model):
    site_name = models.CharField(max_length=150)
    support_email = models.EmailField()
    support_phone = models.CharField(max_length=20)

    def __str__(self):
        return self.site_name
