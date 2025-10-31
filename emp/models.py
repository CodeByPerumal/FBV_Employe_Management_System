from django.db import models

class Employee(models.Model):
    eno = models.IntegerField()
    ename = models.CharField()
    esal = models.FloatField()
    eaddr = models.CharField()

    def __str__(self):
        return f"{self.eno} - {self.ename}"