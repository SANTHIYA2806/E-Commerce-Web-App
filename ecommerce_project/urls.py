"""
URL configuration for ecommerce_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from accounts import views
from django.conf import settings
from django.conf.urls.static import static




urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.signin_view, name='signin'),
    path('signup/', views.signup_view, name='signup'),
    #path('main/', views.main_view, name='main'),
    path('', include('accounts.urls')),
    path('accounts/', include('accounts.urls')),
    path('login/', views.login_view, name='login'),
    path('category/<int:id>/', views.category_products, name='category_products'),
    path('login/', views.login_view, name='login'),
    path('search/', views.search_view, name='search'),
    path('all-products/', views.all_products, name='all_products'),


]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

