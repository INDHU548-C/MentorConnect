from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=100)
    year = models.IntegerField()
    skills = models.CharField(max_length=200, blank=True, default='')

    def __str__(self):
        return self.name
