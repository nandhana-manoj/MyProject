from django.db import models
from Guest.models import *
from User.models import*
#Create your models here.
class tbl_request(models.Model):
    request_date=models.DateField(auto_now_add=True)
    request_status=models.IntegerField(default=0)
    request_amount=models.IntegerField(default=0)
    request_remark=models.CharField(max_length=60,null=True)
    vehicle=models.ForeignKey(tbl_addvehicle,on_delete=models.CASCADE)
    scrapcenter=models.ForeignKey(tbl_scrapcenter,on_delete=models.CASCADE)