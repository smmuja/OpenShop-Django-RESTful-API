from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from openshop_app.serializers import ProductSerializer
from openshop_app.models import Product

class ProductList(APIView):
    def post(self, request):
        product = ProductSerializer(data=request.data, context={'request': request})  # Pass request context
        if product.is_valid(raise_exception=True):
            product.save()
            return Response(product.data, status=status.HTTP_201_CREATED)

        return Response(product.errors, status=status.HTTP_400_BAD_REQUEST)
    

    def get(self, request):
        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True, context={'request': request})  # Pass request context
        return Response({
            "products": serializer.data
        }, status=status.HTTP_200_OK)