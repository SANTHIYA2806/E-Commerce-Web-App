from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.utils import timezone
dob = models.DateField(default=timezone.now)

import os
os.makedirs('/home/dell/ecommerce_project/static', exist_ok=True)


class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("The Email must be set")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.is_active = True  # ✅ Mark user as active
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(email, password, **extra_fields)

class CustomUser(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    dob = models.DateField(null=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    objects = CustomUserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name']

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

from django.db import models

class ProductCategory(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(default="Default description")
    image = models.ImageField(upload_to='category_images/', default='category_images/default_category.jpeg')
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    
class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(default="No description available")
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    quantity = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to='product_images/', default='default_product.jpg')
    category = models.ForeignKey(ProductCategory, on_delete=models.CASCADE)
    updated_at = models.DateTimeField(auto_now=True)
