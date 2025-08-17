from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Consumer(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=15,null=True,blank=True)
    password=models.CharField(max_length=15,blank=True,null=True)
    email=models.EmailField(null=True,blank=True)
    place=models.CharField(max_length=30,null=True,blank=True)
    phone=models.IntegerField(null=True,blank=True)

class Services(models.Model):
    name=models.CharField(max_length=10,null=True,blank=True)    
    description=models.CharField(max_length=200,null=True,blank=True)
    image=models.ImageField(upload_to='service/',null=True,blank=True)
    link=models.CharField(max_length=100,null=True,blank=True)
    def __str__(self):
        return self.name


class Serviceimages(models.Model):
    service=models.ForeignKey(Services,on_delete=models.CASCADE)
    image=models.ImageField(upload_to='servicesextra/',null=True,blank=True)
    description=models.CharField(max_length=100,null=True,blank=True)
    name=models.CharField(max_length=20,null=True,blank=True)

    def __str__(self):
        return self.name