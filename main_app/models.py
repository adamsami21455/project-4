from django.db import models
from django.contrib.auth.models import User


# Create your models here


class PCBuild(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    purpose = models.CharField(max_length=50)
    budget = models.DecimalField(max_digits=10, decimal_places=2)

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='pc_builds')
    components = models.ManyToManyField(
        'Component',related_name='pc_builds',blank=True
        )

    def __str__(self):
        return f'{self.name}'

    class Meta:
        db_table = 'pc_build'
        ordering = ['name']

class Component(models.Model):

    CATEGORY_CHOICES = [
        ('CPU', 'CPU'),
        ('GPU', 'GPU'),
        ('RAM', 'RAM'),
        ('Motherboard', 'Motherboard'),
        ('Storage', 'Storage'),
        ('Power Supply', 'Power Supply'),
        ('Case', 'Case'),
        ('Cooling', 'Cooling'),
    ]

    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    brand = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    specifications = models.TextField()
    image = models.URLField(null=True, blank=True)

    def __str__(self):
        return f'{self.name}'

    class Meta:
        db_table = 'component'
        ordering = ['name']