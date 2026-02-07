from django.db import models


class Category(models.Model):
    name = models.CharField(
        max_length=150,
        verbose_name='اسم التصنيف'
    )

    class Meta:
        verbose_name = 'تصنيف'
        verbose_name_plural = 'التصنيفات'

    def __str__(self):
        return self.name


class Product(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='products',
        verbose_name='التصنيف'
    )
    name = models.CharField(
        max_length=200,
        verbose_name='اسم المنتج'
    )
    description = models.TextField(
        blank=True,
        verbose_name='الوصف'
    )

    class Meta:
        verbose_name = 'منتج'
        verbose_name_plural = 'المنتجات'

    def __str__(self):
        return self.name


class ProductImage(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='images',
        verbose_name='المنتج'
    )
    image_url = models.URLField(
        verbose_name='رابط الصورة'
    )

    class Meta:
        verbose_name = 'صورة منتج'
        verbose_name_plural = 'صور المنتجات'

    def __str__(self):
        return f"صورة - {self.product.name}"


class Price(models.Model):
    product = models.OneToOneField(
        Product,
        on_delete=models.CASCADE,
        related_name='price',
        verbose_name='المنتج'
    )
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='السعر'
    )
    currency = models.CharField(
        max_length=10,
        default='SAR',
        verbose_name='العملة'
    )

    class Meta:
        verbose_name = 'سعر'
        verbose_name_plural = 'الأسعار'

    def __str__(self):
        return f"{self.amount} {self.currency}"


class Inventory(models.Model):
    product = models.OneToOneField(
        Product,
        on_delete=models.CASCADE,
        related_name='inventory',
        verbose_name='المنتج'
    )
    quantity = models.PositiveIntegerField(
        default=0,
        verbose_name='الكمية المتوفرة'
    )

    class Meta:
        verbose_name = 'مخزون'
        verbose_name_plural = 'المخزون'

    def __str__(self):
        return f"{self.product.name} - {self.quantity}"