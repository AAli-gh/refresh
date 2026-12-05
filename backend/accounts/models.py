from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    USERNAME_FIELD = "phone"
    REQUIRED_FIELDS = ["username"]

    class Role(models.TextChoices):
        CUSTOMER = "customer", "مشتری"
        SUPPORT = "support", "پشتیبانی"
        TECHNICIAN = "technician", "تعمیرکار"
        INVENTORY = "inventory", "انباردار"
        FINANCE = "finance", "مالی"
        MANAGER = "manager", "مدیر"

    phone = models.CharField(max_length=16, unique=True, db_index=True)
    role = models.CharField(max_length=16, choices=Role.choices, default=Role.CUSTOMER)
    phone_verified_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.phone
