from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .compare import CompareError, get_products, toggle_product
from .serializers import ProductSerializer


class CompareView(APIView):
    authentication_classes = []
    permission_classes = []

    def get(self, request):
        products = get_products(request)
        return Response({
            "count": len(products),
            "products": ProductSerializer(products, many=True, context={"request": request}).data,
        })

    def post(self, request):
        slug = request.data.get("slug", "")
        if not isinstance(slug, str) or not slug.strip():
            return Response({"detail": "شناسه محصول الزامی است."}, status=status.HTTP_400_BAD_REQUEST)
        try:
            result = toggle_product(request, slug.strip())
        except CompareError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(result)

    def delete(self, request):
        from .compare import clear
        clear(request)
        return Response(status=status.HTTP_204_NO_CONTENT)
