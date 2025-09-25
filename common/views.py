from django.shortcuts import render,redirect
# Create your views here.
from .models import *

def index(request):
    return render(request, 'index.html')

def register(request):
    user = Users.objects.all()
    if request.method == "POST":
        print()
    return render(request, 'register.html')

def login(request):
    return render(request, 'login.html')
