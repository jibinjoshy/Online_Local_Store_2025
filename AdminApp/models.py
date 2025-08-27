from django.db import models

# Create your models here.
class categoryDB(models.Model):
    Category_Name=models.CharField(max_length=50,null=True,blank=True)
    Category_Description=models.CharField(max_length=250,null=True,blank=True)
    Category_Image=models.ImageField(upload_to="Category Image",null=True,blank=True)

class productDB(models.Model):
    CategoryName=models.CharField(max_length=50,null=True,blank=True)
    product_name=models.CharField(max_length=50,null=True,blank=True)
    Product_Description=models.CharField(max_length=250,null=True,blank=True)
    Product_Price=models.IntegerField(null=True,blank=True)
    Product_Image=models.ImageField(upload_to="Product Image",null=True,blank=True)

