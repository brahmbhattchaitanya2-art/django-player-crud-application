from django.db import models

# Create your models here.
class Player(models.Model):
    name=models.CharField(max_length=100)
    run=models.IntegerField()
    test=models.IntegerField()
    email=models.EmailField(unique=True)
    date=models.DateField()
    