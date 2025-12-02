# from django.http import HttpResponse
from django.shortcuts import render
def homepage(request):
    return render(request, 'home.html')
    # return HttpResponse("Welcome to the homepage!")

def register(request):
    return render(request, 'register.html') 