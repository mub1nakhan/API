from rest_framework import serializers
from product.models import ProductCategory, Product


class ProductCategorySerializer(serializers.ModelSerializer):
    product_count = serializers.IntegerField(
        source="products.count", read_only=True
    )
    
    class Meta:
        model=ProductCategory
        fields=["id", "title", "product_count" ,"created_at", "updated_at"]
        
class ProductListSerializers(serializers.ModelSerializer):
    category_name = serializers.CharField(
        source="category.title", read_only=True
    )
    
    class Meta:
        model = Product
        fields = ["id", "name", "category_name", "cost", "stock"]
        
        
class ProductDetailSerializer(serializers.ModelSerializer):
    category= ProductCategorySerializer(read_only=True)
    
    class Meta:
        model = Product
        fields = "__all__"
