from django.db import models

# class Employee(models.Model):
#     name = models.CharField(max_length=100)
#     email = models.EmailField(unique=True)
#     position = models.CharField(max_length=50)
#     department = models.CharField(max_length=50)

#     def __str__(self):
#         return self.name

class Employee(models.Model):
    emp_id = models.CharField(max_length=10, unique=True, null=True, blank=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    position = models.CharField(max_length=50)
    department = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.emp_id or '---'} - {self.name}"
