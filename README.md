# Ex02 Django ORM Web Application
## Date: 01/12/2026

## AIM
To develop a Django application to manage an online food delivery platform like Zomato/Swiggy using Object Relational Mapping (ORM).


## DESIGN STEPS

### STEP 1:
Clone the problem from GitHub

### STEP 2:
Create a new app in Django project

### STEP 3:
Enter the code for admin.py and models.py

### STEP 4:
Execute Django admin and create details for 10 books

## PROGRAM
~~~
admin.py

from django.contrib import admin
from .models import Food, FoodAdmin

admin.site.register(Food, FoodAdmin)

models.py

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
~~~
## OUTPUT

![alt text](<Screenshot 2026-12-01 185728.png>)


## RESULT
Thus the program for creating E-commerce website database using ORM hass been executed successfully
