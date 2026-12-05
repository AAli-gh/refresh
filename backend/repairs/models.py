import secrets
from django.conf import settings
from django.db import models

class RepairRequest(models.Model):
    class Status(models.TextChoices):
        REQUESTED = "requested", "ثبت درخواست"
        RECEIVED = "received", "دریافت دستگاه"
        DIAGNOSING = "diagnosing", "در حال عیب‌یابی"
        WAITING_APPROVAL = "waiting_approval", "در انتظار تأیید هزینه"
        APPROVED = "approved", "هزینه تأیید شد"
        IN_REPAIR = "in_repair", "در حال تعمیر"
        WAITING_PARTS = "waiting_parts", "در انتظار قطعه"
        QUALITY_CHECK = "quality_check", "کنترل کیفیت"
        READY = "ready", "آماده تحویل"
        COMPLETED = "completed", "تحویل شده"
        REJECTED = "rejected", "رد شده"
        CANCELLED = "cancelled", "لغو شده"

    tracking_code = models.CharField(max_length=24, unique=True, editable=False, db_index=True)
    customer_name = models.CharField(max_length=120)
    phone = models.CharField(max_length=20, db_index=True)
    device_type = models.CharField(max_length=60)
    device_brand = models.CharField(max_length=80, blank=True)
    device_model = models.CharField(max_length=120)
    serial_number = models.CharField(max_length=120, blank=True)
    problem_description = models.TextField()
    status = models.CharField(max_length=24, choices=Status.choices, default=Status.REQUESTED)
    internal_note = models.TextField(blank=True)
    estimated_cost = models.PositiveBigIntegerField(null=True, blank=True, help_text="ریال")
    customer_approved_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [models.Index(fields=["phone", "tracking_code"])]

    def save(self, *args, **kwargs):
        if not self.tracking_code:
            self.tracking_code = secrets.token_urlsafe(12).replace("-", "").replace("_", "")[:20].upper()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.tracking_code} - {self.device_model}"

class RepairStatusEvent(models.Model):
    repair = models.ForeignKey(RepairRequest, on_delete=models.CASCADE, related_name="status_events")
    from_status = models.CharField(max_length=24, choices=RepairRequest.Status.choices, blank=True)
    to_status = models.CharField(max_length=24, choices=RepairRequest.Status.choices)
    note = models.CharField(max_length=500, blank=True)
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["created_at"]

    def __str__(self):
        return f"{self.repair.tracking_code}: {self.to_status}"
