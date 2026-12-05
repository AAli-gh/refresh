from django.db import models
from django.utils.text import slugify


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Category(TimeStampedModel):
    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=140, unique=True, allow_unicode=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    sort_order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "name"]
        verbose_name = "دسته‌بندی"
        verbose_name_plural = "دسته‌بندی‌ها"

    def __str__(self):
        return self.name


class Brand(TimeStampedModel):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True, allow_unicode=True)
    logo_url = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "برند"
        verbose_name_plural = "برندها"

    def __str__(self):
        return self.name


class Product(TimeStampedModel):
    class Condition(models.TextChoices):
        NEW = "new", "نو"
        REFURBISHED = "refurbished", "ریفربیشد"
        USED = "used", "کارکرده"

    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="products")
    brand = models.ForeignKey(Brand, on_delete=models.PROTECT, related_name="products", null=True, blank=True)
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, allow_unicode=True)
    sku = models.CharField(max_length=64, unique=True)
    short_description = models.CharField(max_length=300, blank=True)
    description = models.TextField(blank=True)
    price = models.PositiveBigIntegerField(help_text="قیمت به ریال")
    compare_at_price = models.PositiveBigIntegerField(null=True, blank=True, help_text="قیمت قبل از تخفیف به ریال")
    stock_quantity = models.PositiveIntegerField(default=0)
    condition = models.CharField(max_length=16, choices=Condition.choices, default=Condition.NEW)
    image_url = models.URLField(blank=True)
    specifications = models.JSONField(default=dict, blank=True)
    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["is_active", "category"]),
            models.Index(fields=["is_active", "price"]),
            models.Index(fields=["sku"]),
        ]
        verbose_name = "محصول"
        verbose_name_plural = "محصولات"

    def __str__(self):
        return self.name


class ProductVariant(TimeStampedModel):
    """A sellable option such as phone colour, storage capacity or laptop configuration."""
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="variants")
    title = models.CharField(max_length=120, help_text="مثلاً مشکی / حافظه ۲۵۶ گیگابایت")
    sku = models.CharField(max_length=64, unique=True)
    price = models.PositiveBigIntegerField(help_text="قیمت این تنوع به ریال")
    compare_at_price = models.PositiveBigIntegerField(null=True, blank=True, help_text="قیمت قبلی به ریال")
    stock_quantity = models.PositiveIntegerField(default=0)
    image_url = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)
    sort_order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "title"]
        constraints = [
            models.UniqueConstraint(fields=["product", "title"], name="unique_variant_title_per_product"),
        ]

    def __str__(self):
        return f"{self.product.name} - {self.title}"


class ProductImage(TimeStampedModel):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="gallery")
    image_url = models.URLField()
    alt_text = models.CharField(max_length=180, blank=True)
    sort_order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "id"]


class StoreBanner(TimeStampedModel):
    title = models.CharField(max_length=140)
    subtitle = models.CharField(max_length=240, blank=True)
    image_url = models.URLField()
    target_url = models.CharField(max_length=300, blank=True)
    position = models.CharField(max_length=30, default="home")
    sort_order = models.PositiveSmallIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["sort_order", "-created_at"]

    def __str__(self):
        return self.title
