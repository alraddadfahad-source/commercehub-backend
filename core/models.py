from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    phone_number = models.CharField(
        max_length=20,
        blank=True,
        null=True,
        verbose_name='رقم الجوال'
    )

    class Meta:
        verbose_name = 'مستخدم'
        verbose_name_plural = 'المستخدمون'

    def __str__(self):
        return self.username


class Address(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='addresses',
        verbose_name='المستخدم'
    )
    city = models.CharField(
        max_length=100,
        verbose_name='المدينة'
    )
    street = models.CharField(
        max_length=255,
        verbose_name='الشارع'
    )
    postal_code = models.CharField(
        max_length=20,
        verbose_name='الرمز البريدي'
    )
    is_default = models.BooleanField(
        default=False,
        verbose_name='العنوان الافتراضي'
    )

    class Meta:
        verbose_name = 'عنوان'
        verbose_name_plural = 'العناوين'

    def __str__(self):
        return f"{self.city} - {self.street}"


class SiteSetting(models.Model):
    site_name = models.CharField(
        max_length=150,
        verbose_name='اسم الموقع'
    )
    support_email = models.EmailField(
        verbose_name='بريد الدعم'
    )
    support_phone = models.CharField(
        max_length=20,
        verbose_name='هاتف الدعم'
    )

    class Meta:
        verbose_name = 'إعدادات الموقع'
        verbose_name_plural = 'إعدادات الموقع'

    def __str__(self):
        return self.site_name
