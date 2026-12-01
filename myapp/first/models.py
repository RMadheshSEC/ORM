from django.db import models
from django.contrib import admin

class Food(models.Model):
    fid = models.CharField(max_length=20, help_text="Food ID")
    name = models.CharField(max_length=100)
    restaurant = models.CharField(max_length=100)
    price = models.IntegerField()
    customer_email = models.EmailField()

class FoodAdmin(admin.ModelAdmin):
    list_display = ('fid', 'name', 'restaurant', 'price', 'customer_email')