from django.db import models

# Create your models here.
from django.db import models

# Create your models here.
class ProductModel(models.Model):
    id = models.AutoField(primary_key=True)
    p_name = models.CharField(max_length=255)
    p_type = models.CharField(max_length=250)
    p_price = models.FloatField()
    p_quantity = models.IntegerField(default=1)
    def __str__(self):
        return self.p_name

class CartModel(models.Model):
    cart_id = models.AutoField(primary_key=True)
    product = models.ForeignKey(ProductModel,on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    def __str__(self):
        return self.product.p_name