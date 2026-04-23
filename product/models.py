from django.db import models
from django.utils.text import slugify




class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
        
class ProductTypes(models.TextChoices):
    KG = "kg", "Kilogram"
    DONA = "dona", "Dona"
    G = "gram", "Gramm"
    METR = "metr", "Metr"
    

class ProductCategory(BaseModel):
    title = models.CharField(max_length=255, unique=True)
    
    
    def __str__(self):
        return f"Product category: {self.title}"
    
    
class Product(BaseModel):
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    description = models.TextField(null=True, blank=True)
    category = models.ForeignKey(ProductCategory, on_delete=models.CASCADE, related_name="products")
    cost = models.PositiveBigIntegerField(default=0)
    # quantity = models.PositiveSmallIntegerField()
    stock = models.PositiveBigIntegerField(default=0)
    unit = models.CharField(max_length=25, default=ProductTypes.DONA)
    
    
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return f"Product: {self.name}"
    
    def save(self):
        if not self.slug:
            self.slug = slugify(self.name)
        return super().save()