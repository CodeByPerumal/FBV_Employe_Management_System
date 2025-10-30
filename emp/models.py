from django.db import models

class Employee(models.Model):
    eno = models.IntegerField()
    ename = models.CharField()
    esal = models.FloatField()
    eaddr = models.CharField()
