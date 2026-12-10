from django.db import models

class Mentor(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=100)
    experience = models.IntegerField()
    skills = models.CharField(max_length=200)

    def __str__(self):
        return self.name