from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from catalog.views import CategoryViewSet, BrandViewSet, ProductViewSet, StoreBannerViewSet

router = DefaultRouter()
router.register("categories", CategoryViewSet, basename="category")
router.register("brands", BrandViewSet, basename="brand")
router.register("products", ProductViewSet, basename="product")
router.register("banners", StoreBannerViewSet, basename="banner")

urlpatterns = [
    path("api/v1/auth/", include("accounts.urls")),
    path("admin/", admin.site.urls),
    path("api/v1/", include(router.urls)),
    path("api/v1/repairs/", include("repairs.urls")),
]
