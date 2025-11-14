from django.db import models

class Employee(models.Model):
    full_name = models.CharField()
    position = models.CharField()
    age = models.PositiveIntegerField()
    salary = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.full_name
