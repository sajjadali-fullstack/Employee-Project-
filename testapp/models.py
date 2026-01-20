from django.db import models

# Create your models here.

class Employee(models.Model):
# eno, ename, esal,eadd,
    emp_no = models.IntegerField()
    emp_name = models.CharField(max_length=45)
    emp_sal = models.FloatField()
    emp_city = models.CharField(max_length=786)
