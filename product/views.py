from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from product.models import ProductCategory, Product
from product.serializers import ProductCategorySerializer, ProductDetailSerializer, ProductListSerializers
from rest_framework.permissions import IsAuthenticatedOrReadOnly



class ProductCategoryView(ModelViewSet):
    queryset = ProductCategory.objects.all()
    permission_classes = [IsAuthenticatedOrReadOnly]
    serializer_class = ProductCategorySerializer
    
class ProductViewSet(ModelViewSet):
    queryset = Product.objects.filter(is_active=True)
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    def get_serializer_class(self):
        if self.action == "list":
            return ProductListSerializers
        return ProductDetailSerializer