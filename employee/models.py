from django.db import models

# Create your models here.
class Employee(models.Model):
    eid = models.CharField(max_length=10, unique=True)
    ename = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    designation = models.CharField(max_length=100)
    salary = models.IntegerField()

    def __str__(self):
        return self.ename