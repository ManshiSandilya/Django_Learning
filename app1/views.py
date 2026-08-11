from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def home(request):
    return render(request,"pages/home.html",{"name":"home"})
def contact(request):
    return render(request,"pages/contact.html",{"name":"contact"})