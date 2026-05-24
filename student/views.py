from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def students(request):
    return HttpResponse("Welcome to SVECW")

def login_view(request):
    return render(request, 'login.html')