from http.client import HTTPResponse

from django.shortcuts import render

# Create your views here.
def index(request):
    #return HTTPResponse('hello world')
    return render(request, "kali_app/index.html")