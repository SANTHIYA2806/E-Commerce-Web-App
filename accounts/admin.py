from django.contrib import admin
from .models import CustomUser, ProductCategory

admin.site.register(CustomUser)
admin.site.register(ProductCategory)
