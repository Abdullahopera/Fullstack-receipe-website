from django.shortcuts import render

from django.http import HttpResponse

def hellow(request):
    return render(request,'index.html')
def success(request):
    return HttpResponse("Request was successful")

