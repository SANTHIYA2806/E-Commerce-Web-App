from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from .forms import SignUpForm, SignInForm
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.contrib import messages
from .models import CustomUser, Category
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth.decorators import login_required
import json
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, render
from .models import ProductCategory, Product
from django.db.models import Q
from .models import ProductCategory, Product
from datetime import datetime
from django.contrib.auth import logout
from django.contrib import messages
from django.shortcuts import redirect
from django.conf import settings
from elasticsearch import Elasticsearch
import re


def category_items_view(request, category_id):
    category = get_object_or_404(ProductCategory, id=category_id)
    products = Product.objects.filter(category=category)[:15]
    context = {
        'category': category,
        'products': products
    }
    return render(request, 'accounts/category_items.html', context)

def signup_view(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        dob = request.POST.get("dob")
        email = request.POST.get("email")
        password = request.POST.get("password")

        user = CustomUser(
            first_name=first_name,
            last_name=last_name,
            dob=dob,
            email=email
        )
        user.set_password(password)  # ✅ This is important
        user.is_active = True        # ✅ Make sure they can login
        user.save()

        return redirect("signin_page")
    
    return render(request, "accounts/signup.html")
def signin_view(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        user = authenticate(request, email=email, password=password)

        if user is not None:
            login(request, user)
            next_url = request.GET.get('next')
            if next_url:
                return redirect(next_url)
            return redirect("main_page")
        else:
            messages.error(request, "Invalid email or password.")
            return render(request, "accounts/signin.html")
    
    return render(request, "accounts/signin.html")


def main_page(request):
    categories = ProductCategory.objects.all()
    return render(request, 'accounts/main.html', {'categories': categories})




# JWT TOKEN VIEW
class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token['email'] = user.email
        token['first_name'] = user.first_name
        return token


class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer



# WEB REGISTER VIEW
def web_register(request):
    if request.method == "POST":
        fname = request.POST.get('fname')
        lname = request.POST.get('lname')
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = User.objects.create_user(username=email, first_name=fname, last_name=lname, email=email, password=password)
        return redirect('signin')
    return redirect('signup')

def login_view(request):
    ...
    return render(request, 'accounts/signin.html')  # instead of 'login.html'


# API LOGIN FOR JWT
@api_view(['POST'])
def api_login(request):
    data = request.data
    email = data.get('email')
    password = data.get('password')
    user = authenticate(username=email, password=password)
    if user:
        refresh = RefreshToken.for_user(user)
        return Response({
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        })
    else:
        return Response({'detail': 'Invalid credentials'}, status=401)

def all_products(request):
    products = Product.objects.all().order_by('name')  # Alphabetical order
    paginator = Paginator(products, 10)  # 10 per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'accounts/all_products.html', {'page_obj': page_obj})

def search_products(request):
    query = request.GET.get("q", "")
    results = []

    if query:
        es = Elasticsearch(
            "https://localhost:9200",
            basic_auth=("elastic", "fsaGl0c*yzQV03Bb+48O"),
            verify_certs=False
        )

        # Try to extract price (like "under 50")
        price_match = re.search(r'under\s+(\d+)', query.lower())
        price_limit = float(price_match.group(1)) if price_match else None

        # Remove "under 50" from query so we search just the product/category terms
        clean_query = re.sub(r'under\s+\d+', '', query, flags=re.IGNORECASE).strip()

        # Build Elasticsearch query dynamically
        es_query = {
            "bool": {
                "must": [],
                "filter": []
            }
        }

        # Add text match (for name, description, category)
        if clean_query:
            es_query["bool"]["must"].append({
                "multi_match": {
                    "query": clean_query,
                    "fields": ["name", "description", "category"]
                }
            })

        # Add price filter
        if price_limit is not None:
            es_query["bool"]["filter"].append({
                "range": {
                    "price": {
                        "lte": price_limit
                    }
                }
            })

        # Search in Elasticsearch
        try:
            response = es.search(index="products", query=es_query)
            hits = response.get("hits", {}).get("hits", [])
            results = [hit["_source"] for hit in hits]
        except Exception as e:
            print("Elasticsearch error:", e)

    return render(request, "accounts/search_results.html", {
        "results": results,
        "query": query
    })

def category_products(request, id):
    category = get_object_or_404(ProductCategory, id=id)
    products = Product.objects.filter(category=category)[:15]  # Limit to 15
    context = {
        'category': category,
        'products': products
    }
    return render(request, 'accounts/category_items.html', context)


def search_view(request):
    query = request.GET.get('q')
    results = []

    if query:
        results = Product.objects.filter(name__icontains=query)

    return render(request, 'search_results.html', {
        'query': query,
        'results': results
    })

def logout_view(request):
    logout(request)
    messages.success(request, "Welcome again")
    return redirect('signin') # Replace with your actual sign-in URL name


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'products/product_detail.html', {'product': product})
