from django.contrib import admin
from .models import RepairRequest, RepairStatusEvent

class RepairStatusEventInline(admin.TabularInline):
    model = RepairStatusEvent
    extra = 0
    readonly_fields = ("from_status", "to_status", "note", "actor", "created_at")

@admin.register(RepairRequest)
class RepairRequestAdmin(admin.ModelAdmin):
    list_display = ("tracking_code", "customer_name", "phone", "device_model", "status", "created_at")
    list_filter = ("status", "device_type", "created_at")
    search_fields = ("tracking_code", "customer_name", "phone", "device_model")
    readonly_fields = ("tracking_code", "created_at", "updated_at")
    inlines = [RepairStatusEventInline]

@admin.register(RepairStatusEvent)
class RepairStatusEventAdmin(admin.ModelAdmin):
    list_display = ("repair", "from_status", "to_status", "actor", "created_at")
    readonly_fields = ("repair", "from_status", "to_status", "note", "actor", "created_at")
