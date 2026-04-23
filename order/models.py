from django.db import models
from cart.models import User
from product.models import BaseModel
from typing import TYPE_CHECKING
from product.models import Product


class Order(BaseModel):
    status_choices = (
        ("pending", "Kutilmoqda"),
        ("shipping", "Yetkazib berilmoqda"),
        ("delivered", "Yetkazildi"),
        ("cancelled", "Bekor qilindi"),
    )
    user: User = models.ForeignKey(User, on_delete=models.CASCADE, related_name="order")
    status = models.CharField(max_length=12, choices=status_choices, default="pending")
    phone = models.CharField(max_length=13, blank=True, null=True)
    total_price = models.IntegerField(default=0)
    shipping_adress = models.TextField(null=True, blank=True)
    notes = models.TextField(blank=True)
    
    
    def __str__(self):
        return f"Order #{self.id} - {self.user.username}"
    
    
class OrderItem(BaseModel):
    order: Order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="item")
    product: Product = models.ForeignKey("product.Product", on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    price = models.IntegerField(default=0)
    
    @property 
    def total_price(self):
        return self.price * self.quantity