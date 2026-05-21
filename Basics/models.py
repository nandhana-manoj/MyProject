from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=100)
    topic = models.CharField(max_length=100)
    scholarship = models.IntegerField()
    amount = models.FloatField()
    final_fee = models.FloatField()