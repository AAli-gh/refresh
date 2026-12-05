from rest_framework import serializers
from .serializers import ProductSerializer


class CompareToggleSerializer(serializers.Serializer):
    slug = serializers.SlugField()


class CompareResultSerializer(serializers.Serializer):
    added = serializers.BooleanField()
    count = serializers.IntegerField()
    slugs = serializers.ListField(child=serializers.CharField())
