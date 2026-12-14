from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MaxValueValidator, MinValueValidator


# Create your models here


class PCBuild(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    purpose = models.CharField(max_length=50)
    budget = models.DecimalField(max_digits=10, decimal_places=2)

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='pc_builds')

    def __str__(self):
        return f'{self.name}'

    class Meta:
        db_table = 'pc_build'
        ordering = ['name']


