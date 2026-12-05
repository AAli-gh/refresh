from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, validators=[validate_password])
    password_confirm = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["phone", "password", "password_confirm", "first_name", "last_name"]
    
    def validate_phone(self, value):
        normalized = value.replace(" ", "").replace("-", "")
        if not normalized.startswith("+"):
            normalized = normalized
        if not normalized.isdigit() and not (normalized.startswith("+") and normalized[1:].isdigit()):
            raise serializers.ValidationError("شماره موبایل معتبر نیست.")
        if len(normalized.lstrip("+")) < 8 or len(normalized.lstrip("+")) > 15:
            raise serializers.ValidationError("طول شماره موبایل معتبر نیست.")
        return normalized

    def validate(self, attrs):
        if attrs["password"] != attrs["password_confirm"]:
            raise serializers.ValidationError({"password_confirm": "تکرار رمز عبور مطابقت ندارد."})
        return attrs

    def create(self, validated_data):
        validated_data.pop("password_confirm")
        phone = validated_data["phone"]
        return User.objects.create_user(username=phone, **validated_data)

class PhoneTokenObtainPairSerializer(TokenObtainPairSerializer):
    username_field = "phone"

    def validate(self, attrs):
        attrs["username"] = attrs.pop("phone")
        return super().validate(attrs)

class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "phone", "first_name", "last_name", "role", "date_joined"]
        read_only_fields = ["id", "phone", "role", "date_joined"]
