from django.db import models
from django.conf import settings
from catalog.models import Product


class Cart(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        verbose_name='المستخدم'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='تاريخ الإنشاء'
    )

    class Meta:
        verbose_name = 'سلة'
        verbose_name_plural = 'السلال'

    def __str__(self):
        return f"سلة {self.user}"


class CartItem(models.Model):
    cart = models.ForeignKey(
        Cart,
        on_delete=models.CASCADE,
        related_name='items',
        verbose_name='السلة'
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        verbose_name='المنتج'
    )
    quantity = models.PositiveIntegerField(
        default=1,
        verbose_name='الكمية'
    )

    class Meta:
        verbose_name = 'عنصر سلة'
        verbose_name_plural = 'عناصر السلة'

    def __str__(self):
        return f"{self.product} x {self.quantity}"


class Order(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        verbose_name='المستخدم'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='تاريخ الطلب'
    )
    status = models.CharField(
        max_length=50,
        default='pending',
        verbose_name='حالة الطلب'
    )

    class Meta:
        verbose_name = 'طلب'
        verbose_name_plural = 'الطلبات'

    def __str__(self):
        return f"طلب #{self.id}"


class OrderItem(models.Model):
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name='items',
        verbose_name='الطلب'
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        verbose_name='المنتج'
    )
    quantity = models.PositiveIntegerField(
        verbose_name='الكمية'
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='السعر'
    )

    class Meta:
        verbose_name = 'عنصر طلب'
        verbose_name_plural = 'عناصر الطلبات'

    def __str__(self):
        return f"{self.product} ({self.quantity})"


class PaymentTransaction(models.Model):
    order = models.OneToOneField(
        Order,
        on_delete=models.CASCADE,
        verbose_name='الطلب'
    )
    transaction_id = models.CharField(
        max_length=100,
        verbose_name='رقم العملية'
    )
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='المبلغ'
    )
    payment_method = models.CharField(
        max_length=50,
        verbose_name='طريقة الدفع'
    )
    status = models.CharField(
        max_length=50,
        verbose_name='حالة الدفع'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='تاريخ العملية'
    )

    class Meta:
        verbose_name = 'عملية دفع'
        verbose_name_plural = 'عمليات الدفع'

    def __str__(self):
        return self.transaction_id
