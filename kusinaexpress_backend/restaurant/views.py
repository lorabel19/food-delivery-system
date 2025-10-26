from django.shortcuts import render

def index(request):
    return render(request, 'restaurant/index.html')

from django.shortcuts import render

def login_view(request):
    return render(request, 'restaurant/login.html')

# restaurant/views.py
from django.shortcuts import render

def home(request):
    return render(request, 'restaurant/home.html')
