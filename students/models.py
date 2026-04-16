from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=100,null=True, blank=True)
    grade = models.CharField(max_length=10)

    def __str__(self):
        return self.name
