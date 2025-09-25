from django.db import models

# Create your models here.

class Users (models.Model):
    firstname = models.CharField(max_length=50, default="", blank=True)
    lastname = models.CharField(max_length=50, default="", blank=True)
    username = models.CharField(max_length=50, default="", blank=True)
    email = models.CharField(max_length=50, default="", blank=True)
    password = models.CharField(max_length=50, default="", blank=True)
    profile_pic = models.ImageField(upload_to='profile/', blank=True)
    def __str__(self):
        return self.username
    
    class Meta:
        verbose_name = "Users"
        verbose_name_plural = "Register User"
