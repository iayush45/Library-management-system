from django.db import models

# Create your models here.
from django.db import models

class Student(models.Model):
    student_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    branch = models.CharField(max_length=100, blank=True)
    joined_on = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name