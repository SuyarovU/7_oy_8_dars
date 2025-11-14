from django.db import models

class Student(models.Model):
    name = models.CharField()
    subject = models.CharField()
    score = models.IntegerField()

    def __str__(self):
        return self.name
