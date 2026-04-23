from rest_framework import serializers
from product.serializers import ProductListSerializers
from order.models import Order, OrderItem


class OrderItemSerializer(serializers.ModelSerializer):
    prodeuct_detail = ProductListSerializers(source = "product", read_only = True)
    
    class Meta:
        model = OrderItem
        fields = ["id", "product_detail", "quantity", "price", "total_price"]
        
class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many= True, read_only=True)
    
    class Meta:
        model = Order
        fields = ["id", "status", "total_price", "shipping_address", "phone",
                  "phone", "items", "created_at", "updated_at"]
        
        read_only_fields = ["created_at", "updated_at", "total_price"]
        
        
        
class OrderCreateSerializer(serializers.ModelSerializer):
    shipping_address = serializers.CharField()
    phone = serializers.CharField(max_lenth = 13)
    notes = serializers.CharField(required=False, allow_blank = True)
    
    
    
    
    
        