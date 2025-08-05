from django.urls import path
from . import views
from rest_framework_simplejwt.views import TokenRefreshView
from .views import main_page, signup_view, signin_view, MyTokenObtainPairView
from .views import search_products
from .views import product_detail



urlpatterns = [
    path('api/token/', MyTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/token/', views.api_login, name='api_login'),
    path('register/', views.web_register, name='web_register'),
    path("signup/", views.signup_view, name="signup_page"),
    path("signin/", views.signin_view, name="signin_page"),
    path('products/', views.all_products, name='all_products'),  # Coming soon
    path('category/<int:category_id>/', views.category_items_view, name='category_items'),
    path('accounts/signin/', signin_view, name='signin_page'),
    path('accounts/mainpage/', main_page, name='main_page'),
    path('mainpage/', main_page, name='main_page'), 
    path('category/<int:id>/', views.category_products, name='category_products'),
    path('all-products/', views.all_products, name='all_products'),
    path('logout/', views.logout_view, name='logout'),
    path("search/", views.search_products, name="search_products"),
    path("search/", search_products, name="search_products"),
    path('product/<int:pk>/', product_detail, name='product_detail'),

]
