from django.http import HttpResponse
from django.shortcuts import redirect,render


def welcome(request):
    return HttpResponse("Welcome to all")
def login(request):
    return redirect('welcome')
colleges={
    'svecw':"Shri vishnu",
    'vit':"vishnu",
}
def department(request,col):
    clg=colleges[col]
    return HttpResponse(f"I am from{clg}")