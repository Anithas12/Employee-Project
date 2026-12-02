from django.db import models

from django.contrib.auth.models import AbstractUser

# Create your models here.

class DepartmentChoices(models.TextChoices) :

    TECHNICAL = 'Technical', 'Technical'

    SALES = 'Sales','Sales'

    BUSSINESS ='Bussiness','Bussiness'

class employee(AbstractUser) :

    name = models.CharField(max_length=50)

    employee_id = models.IntegerField(max_length=50)

    department = models.CharField(max_length=100, choices= DepartmentChoices.choices)

    destination = models.CharField(max_length=50)

    salary = models.IntegerField(max_length=100)


class Meta :
        verbose_name = 'employee'

        verbose_name_plural = 'employee'

def __str__(self) :

     return {self.name}