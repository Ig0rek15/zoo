from django.conf import settings
from django.db import models
from django.templatetags.static import static


class Category(models.Model):
    name = models.CharField("Название", max_length=120, unique=True)

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
        ordering = ("name",)

    def __str__(self) -> str:
        return self.name


class Product(models.Model):
    name = models.CharField("Название", max_length=200)
    description = models.TextField("Описание")
    price = models.DecimalField("Цена", max_digits=10, decimal_places=2)
    image = models.ImageField("Изображение", upload_to="products/", blank=True, null=True)
    stock_quantity = models.PositiveIntegerField("Остаток", default=0)
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="products",
        verbose_name="Категория",
    )
    available = models.BooleanField("В наличии", default=True)

    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товары"
        ordering = ("name",)

    def __str__(self) -> str:
        return f"{self.name} ({self.category.name})"

    @property
    def image_url(self) -> str:
        if self.image:
            image_value = str(self.image)
            if image_value.startswith(("http://", "https://")):
                return image_value
            try:
                return self.image.url
            except (ValueError, OSError):
                pass
        return static("images/product-placeholder.svg")


class CartItem(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="cart_items",
        verbose_name="Пользователь",
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="cart_items",
        verbose_name="Товар",
    )
    quantity = models.PositiveIntegerField("Количество", default=1)
    created_at = models.DateTimeField("Создано", auto_now_add=True)
    updated_at = models.DateTimeField("Обновлено", auto_now=True)

    class Meta:
        verbose_name = "Позиция корзины"
        verbose_name_plural = "Позиции корзины"
        unique_together = ("user", "product")
        ordering = ("-updated_at",)

    def __str__(self) -> str:
        return f"{self.user.username}: {self.product.name} x {self.quantity}"

    @property
    def total_price(self):
        return self.product.price * self.quantity
