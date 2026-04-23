from rest_framework import serializers
from product.serializers import ProductListSerializers
from cart.models import Cart, CartItem


class CartItemSerializer(serializers.ModelSerializer):
    product_detail = ProductListSerializers(source = "product", read_only = True)
    total_price = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = CartItem
        fields = ["id", "product_detail", "quantity", "total_price"]
        
class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many= True, read_only=True)
    total_items = serializers.IntegerField(read_only = True)
    total_price = serializers.IntegerField(read_only = True)

    class Meta:
        model = Cart
        fields = ["id", "items", "total_price", "total_items", "created_at", "updated_at"]
        
    