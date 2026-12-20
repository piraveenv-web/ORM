EX-02  ORM Web Application
AIM

To develop a Django Application to store and retrieve data from a Course Registration Database using ORM.

DESIGN STEPs

STEP 1:
Clone the problem from GitHub

STEP 2:
Create a new app in Django project

STEP 3:
Enter the code for admin.py and models.py

STEP 4:
Detect changes and create migration files that describe how to modify the database schema

STEP 5:
Execute the migration files and update the database schema to match your Django models

STEP 6:
Create a superuser with full access rights to all models and data through the admin interface.

STEP 7:
Apply the migration files of the created app to the database

STEP 8:
Execute Django admin using localhost and create details for 10 entries

PROGRAM:
from django.db import models

class Product(models.Model): 
    sno = models.IntegerField() 
    
    product_name = models.CharField(max_length=100)
    
    product_type = models.CharField(max_length=100) 
    
    price = models.IntegerField()
    
    year = models.IntegerField()
    

    def __str__(self):
    
        return self.product_name
        
        from django.contrib import admin
        
from .models import Product


admin.site.register(Product)


from django.shortcuts import render

from .models import Product


def home(request):

    products = Product.objects.all()
    
    return render(request, 'amazon/home.html',
    
                  {'products': products})
                  
                  from django.urls import path
                  
from . import views


urlpatterns = [

    path('', views.home, name='home'),
    
]from django.contrib import admin

from django.urls import path, include



urlpatterns = [

    path('admin/', admin.site.urls),
    
    path('', include('amazon.urls')),

    
]

<!DOCTYPE html>

<html>
    
<head>
    
    <title>Amazon - Online Shopping</title>
    
    <style>
        body {
            margin: 0;
            font-family: Arial;
            background: #e3e6e6;
        }
        header {
            background: #131921;
            color: white;
            padding: 18px;
            font-size: 25px;
            font-weight: bold;
        }
        nav {
            background: #232f3e;
            color: white;
            padding: 12px;
        }
        h2 {
            margin: 20px;
        }
        .products {
            display: grid;
            grid-template-columns:
            repeat(auto-fit, minmax(220px, 1fr));
            gap: 20px;
            padding: 20px;
        }
        .product {
            background: white;
            padding: 20px;
            border-radius: 5px;
            text-align: center;
        }
        .product h3 {
            color: #007185;
        }
        .price {
            color: #b12704;
            font-size: 20px;
            font-weight: bold;
        }
    </style>

OUTPUT:
<img width="1600" height="580" alt="WhatsApp Image 2026-12-19 at 10 35 51 AM" src="https://github.com/user-attachments/assets/ee35c252-a3b0-4541-8027-f208c55c6c9e" />

RESULT

Thus, the program for creating a Course Registration Database  using ORM has been executed successfully.
