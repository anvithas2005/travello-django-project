from django.shortcuts import render
from django.http import HttpResponse


def home(request):
    return render(request,'home.html',{'name':'Anvitha'})

def add(request):
    val1 = int(request.POST['num1'])
    val2 = int(request.POST['num2'])
    res = int(val1) + int(val2)
    print(res)
    return render(request,'result.html',{'result':res})
    #
    return render(request,'result.html')



