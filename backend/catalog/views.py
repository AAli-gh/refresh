from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from .models import Brand, Category, Product, StoreBanner
from .serializers import BrandSerializer, CategorySerializer, ProductSerializer, StoreBannerSerializer


class PublicReadOnlyViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = [AllowAny]


class CategoryViewSet(PublicReadOnlyViewSet):
    queryset = Category.objects.filter(is_active=True)
    serializer_class = CategorySerializer
    search_fields = ["name", "description"]
    ordering_fields = ["name", "sort_order"]


class BrandViewSet(PublicReadOnlyViewSet):
    queryset = Brand.objects.filter(is_active=True)
    serializer_class = BrandSerializer
    search_fields = ["name"]
    ordering_fields = ["name"]


class ProductViewSet(PublicReadOnlyViewSet):
    queryset = (
        Product.objects.filter(is_active=True, category__is_active=True)
        .select_related("category", "brand")
        .prefetch_related("variants", "gallery")
    )
    serializer_class = ProductSerializer
    lookup_field = "slug"
    filterset_fields = ["category__slug", "brand__slug", "condition", "is_featured"]
    search_fields = ["name", "sku", "short_description", "description"]
    ordering_fields = ["price", "created_at", "name"]


class StoreBannerViewSet(PublicReadOnlyViewSet):
    queryset = StoreBanner.objects.filter(is_active=True)
    serializer_class = StoreBannerSerializer
    filterset_fields = ["position"]
