from rest_framework import serializers
from .models import RepairRequest, RepairStatusEvent

class RepairCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = RepairRequest
        fields = [
            "customer_name", "phone", "device_type", "device_brand",
            "device_model", "serial_number", "problem_description",
        ]

    def validate_phone(self, value):
        normalized = value.replace(" ", "").replace("-", "")
        if len(normalized) < 8 or len(normalized) > 16:
            raise serializers.ValidationError("شماره تماس معتبر نیست.")
        return normalized

class RepairTrackSerializer(serializers.ModelSerializer):
    status_label = serializers.CharField(source="get_status_display", read_only=True)

    class Meta:
        model = RepairRequest
        fields = [
            "tracking_code", "device_type", "device_brand", "device_model",
            "status", "status_label", "estimated_cost", "created_at", "updated_at",
        ]

class RepairStatusEventSerializer(serializers.ModelSerializer):
    status_label = serializers.CharField(source="get_to_status_display", read_only=True)
    class Meta:
        model = RepairStatusEvent
        fields = ["from_status", "to_status", "status_label", "note", "created_at"]
