from django.shortcuts import get_object_or_404
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from catalog.models import Product
from .models import WishlistItem
from .serializers import WishlistItemSerializer


class WishlistListView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = WishlistItemSerializer

    def get_queryset(self):
        return WishlistItem.objects.filter(user=self.request.user).select_related(
            "product", "product__category", "product__brand"
        ).prefetch_related("product__variants", "product__gallery")


class WishlistToggleView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        slug = request.data.get("slug", "")
        product = get_object_or_404(Product, slug=slug, is_active=True)
        item, created = WishlistItem.objects.get_or_create(user=request.user, product=product)
        if not created:
            item.delete()
            return Response({"saved": False, "slug": product.slug})
        return Response({"saved": True, "slug": product.slug}, status=status.HTTP_201_CREATED)


class WishlistRemoveView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, item_id):
        deleted, _ = WishlistItem.objects.filter(user=request.user, pk=item_id).delete()
        if not deleted:
            return Response({"detail": "مورد علاقه پیدا نشد."}, status=status.HTTP_404_NOT_FOUND)
        return Response(status=status.HTTP_204_NO_CONTENT)
