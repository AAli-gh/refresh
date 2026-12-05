from django.db import transaction
from django.shortcuts import get_object_or_404
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from catalog.models import Product
from .models import Cart, CartItem
from .serializers import CartItemSerializer, CartItemWriteSerializer


class CartView(APIView):
    permission_classes = [IsAuthenticated]

    def get_cart(self):
        cart, _ = Cart.objects.get_or_create(user=self.request.user)
        return cart

    def get(self, request):
        cart = self.get_cart()
        items = cart.items.select_related("product", "product__category", "product__brand", "variant").prefetch_related("product__variants", "product__gallery")
        data = CartItemSerializer(items, many=True).data
        return Response({"items": data, "items_count": sum(x["quantity"] for x in data), "subtotal": sum(x["line_total"] for x in data)})

    def post(self, request):
        serializer = CartItemWriteSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        cart = self.get_cart()
        with transaction.atomic():
            item, created = CartItem.objects.select_for_update().get_or_create(
                cart=cart, product=data["product"], variant=data["variant"], defaults={"quantity": data["quantity"]}
            )
            if not created:
                item.quantity += data["quantity"]
                if item.quantity > 20:
                    return Response({"detail": "حداکثر تعداد هر قلم ۲۰ عدد است."}, status=status.HTTP_400_BAD_REQUEST)
                item.save(update_fields=["quantity", "updated_at"])
        return Response(CartItemSerializer(item).data, status=status.HTTP_201_CREATED if created else status.HTTP_200_OK)


class CartItemDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, item_id):
        quantity = request.data.get("quantity")
        if not isinstance(quantity, int) or isinstance(quantity, bool) or not 1 <= quantity <= 20:
            return Response({"detail": "تعداد باید عددی بین ۱ تا ۲۰ باشد."}, status=400)
        item = get_object_or_404(CartItem, pk=item_id, cart__user=request.user)
        item.quantity = quantity
        item.save(update_fields=["quantity", "updated_at"])
        return Response(CartItemSerializer(item).data)

    def delete(self, request, item_id):
        deleted, _ = CartItem.objects.filter(pk=item_id, cart__user=request.user).delete()
        return Response(status=204 if deleted else 404)
