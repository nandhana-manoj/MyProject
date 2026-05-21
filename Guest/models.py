from django.db import models
from Administrator.models import *

# Create your models here.
class tbl_newuser(models.Model):
   user_name=models.CharField(max_length=50)
   user_email=models.CharField(max_length=50)
   user_contact=models.CharField(max_length=50)
   user_password=models.CharField(max_length=50)
   user_address=models.CharField(max_length=50)
   user_photo=models.FileField(upload_to='Assets/UserDocs/')
   user_proof=models.FileField(upload_to='Assets/UserDocs/')
   user_gender=models.CharField(max_length=60)
   user_dob=models.DateField()
   place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)
class tbl_scrapcenter(models.Model):
   scrap_name=models.CharField(max_length=50)
   scrap_email=models.CharField(max_length=50)
   scrap_contact=models.CharField(max_length=50)
   scrap_password=models.CharField(max_length=50)
   scrap_address=models.CharField(max_length=50)
   scrap_photo=models.FileField(upload_to='Assets/UserDocs/')
   scrap_proof=models.FileField(upload_to='Assets/UserDocs/')
   place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)
   scrap_status=models.IntegerField(default=0)