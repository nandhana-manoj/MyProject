from django.db import models
from Guest.models import*

class tbl_complaint(models.Model):
    complaint_title=models.CharField(max_length=60)
    complaint_content=models.CharField(max_length=60)
    complaint_date=models.DateField(auto_now_add=True)
    complaint_status=models.IntegerField(default=0)
    complaint_reply=models.CharField(max_length=60,null=True)
    userid=models.ForeignKey(tbl_newuser,on_delete=models.CASCADE,null=True)
    scrapcenterid=models.ForeignKey(tbl_scrapcenter,on_delete=models.CASCADE,null=True)

class tbl_feedback(models.Model):
    fb_content=models.CharField(max_length=60)
    fb_date=models.DateField(auto_now_add=True)
    user=models.ForeignKey(tbl_newuser,on_delete=models.CASCADE)

class tbl_addvehicle(models.Model):
    newuser=models.ForeignKey(tbl_newuser,on_delete=models.CASCADE)
    model=models.ForeignKey(tbl_model,on_delete=models.CASCADE)
    manufacture_yr=models.IntegerField(null=True)
    fuel_type=models.CharField(max_length=60)
    transmission_type=models.CharField(max_length=60)
    vehicle_mileage=models.IntegerField(null=True)
    vehicle_condition=models.CharField(max_length=60)
    is_rc_available=models.BooleanField(default=True)
    insurance_status=models.CharField(max_length=60)
    vehicle_description=models.TextField(max_length=60)
    vehicle_status=models.IntegerField(null=True)
    created_date=models.DateField(auto_now_add=True)
    
class tbl_gallery(models.Model):
    gallery_file=models.FileField(upload_to='Assets/UserDocs/')
    vehicle=models.ForeignKey(tbl_addvehicle,on_delete=models.CASCADE)

class tbl_sendrequest(models.Model):
    request_date=models.DateField(auto_now_add=True)
    request_status=models.IntegerField(default=0)
    request_amount=models.CharField(max_length=50,null=True)
    request_remark=models.CharField(max_length=50,null=True)
    vehicle=models.ForeignKey(tbl_addvehicle,on_delete=models.CASCADE)
    scrapcenter=models.ForeignKey(tbl_scrapcenter,on_delete=models.CASCADE)
