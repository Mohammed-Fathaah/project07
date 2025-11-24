from django.db import models

# Create your models here.

class students(models.Model):
    name=models.TextField()
    email=models.EmailField(max_length=255, null=True, blank=True)
    age=models.IntegerField()
    course=models.TextField()

    def __str__(self):
        return self.name