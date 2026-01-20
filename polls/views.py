from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse ("Hello World, You are in the pools index")

def test(request):
    return HttpResponse("tryng a new page")
