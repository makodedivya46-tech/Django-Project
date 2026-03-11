from django.db import models

# Create your models here.


class Employees(models.Model):
    Name=models.CharField(max_length=20)
    Email=models.EmailField()
    Contact=models.CharField(max_length=10)
    Password=models.CharField(max_length=20)
    cpassword=models.CharField(max_length=20,null=True)
    Photo=models.ImageField(upload_to='image')
    Audio=models.FileField(upload_to='audios/',null=True, blank=True)
    Video=models.FileField(upload_to='videos/',null=True, blank=True)
    Resume=models.FileField(upload_to='resume/',null=True,blank=True)
    Qualification=models.CharField(max_length=50)
    Gender=models.CharField(max_length=20)
    State=models.CharField(max_length=50)

class Employee(models.Model):
    Name=models.CharField(max_length=50)
    Email=models.EmailField()
    Contact=models.CharField(max_length=11)
    Image=models.ImageField(upload_to='image')
    Code=models.CharField(max_length=20)
    Dept= models.CharField(max_length=20,null=True)
    

class Department(models.Model):
    Dep_name = models.CharField(max_length=20)
    Dep_desc = models.CharField(max_length=20)
    Dep_head = models.CharField(max_length=20)
    
class Query(models.Model):
    Name=models.CharField(max_length=50)
    Email=models.EmailField()
    Dept=models.CharField(max_length=50)
    Query=models.TextField()
    Status=models.CharField(default='pending')
    Reply=models.CharField(max_length=200,null=True)




class Item(models.Model):
    item_name=models.CharField(max_length=40)
    item_des=models.CharField(max_length=40)
    item_price=models.CharField(max_length=40)
    item_image=models.FileField(upload_to='image')
    item_color=models.CharField(max_length=20)
    item_categery=models.CharField(max_length=30)
    item_quantity=models.IntegerField(null=True)
