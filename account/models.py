from django.db import models

class Customer(models.Model):
    name=models.CharField(max_length=100)
    phone=models.CharField(max_length=12)
    email=models.CharField(max_length=200)
    date_created=models.DateTimeField(auto_now_add=True,null=True)
    
    def __str__(self):
        return self.name
    
class Tag(models.Model):
    name=models.CharField(max_length=200,null=True)
    def __str__(self):
        return self.name
    
class Product(models.Model):
    CATEGORY=(
        ('Indoor','Indoor'),
        ('Out door','Out door'),
    )
    name=models.CharField(max_length=100,null=True)
    price=models.FloatField(null=True)
    category=models.CharField(max_length=100,null=True,choices=CATEGORY)
    description=models.CharField(max_length=200,null=True,blank=True)
    date_created=models.DateTimeField(auto_now_add=True,null=True)
    pic=models.ImageField(blank=True,upload_to='product_image/')
    tags=models.ManyToManyField(Tag)
    def __str__(self):
        return self.name
    
class Order(models.Model):
    STATUS={
        ('Pending','Pending'),
        ('Out for delivery','Out for delivery'),
        ('Delivered','Delivered'),
    }
    customer=models.ForeignKey(Customer,null=True,on_delete=models.CASCADE)
    product=models.ForeignKey(Product,null=True,on_delete=models.CASCADE)
    date_created=models.DateTimeField(auto_now_add=True,null=True)
    status=models.CharField(max_length=100,null=True,choices=STATUS) 


    def __str__(self):
        return self.product.name