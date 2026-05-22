from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from openshop_app.serializers import ProductSerializer
from openshop_app.models import Product
from django.http import Http404


class ProductList(APIView):
    def post(self, request):
        product = ProductSerializer(data=request.data, context={'request': request})  # Pass request context
        if product.is_valid(raise_exception=True):
            product.save()
            return Response(product.data, status=status.HTTP_201_CREATED)

        return Response(product.errors, status=status.HTTP_400_BAD_REQUEST)
    

    def get(self, request):
        products = Product.objects.all()


        # Look for 'name' in the query parameters (?name=...)
        name_query = request.query_params.get('name', None)

        location_query = request.query_params.get('location', None)

        # Filter the queryset if the parameter exists
        if name_query:
            products = products.filter(name__icontains=name_query)

        if location_query:
            products = products.filter(location__icontains=location_query)

        serializer = ProductSerializer(products, many=True, context={'request': request})  # Pass request context
        return Response({
            "products": serializer.data
        }, status=status.HTTP_200_OK)
    



class ProductDetail(APIView):
    def get_object(self, pk):
        try:
            return Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            raise Http404

    def get(self, request, pk):
        product = self.get_object(pk)
        serializer = ProductSerializer(product, context={'request': request})  # Pass request context
        return Response(serializer.data)
    
    def put(self, request, pk):
        product = self.get_object(pk)
        serializer = ProductSerializer(product, data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, pk):
        product = self.get_object(pk)
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
 