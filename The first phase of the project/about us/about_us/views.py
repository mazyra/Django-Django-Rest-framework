from django.http.response import HttpResponse
from django.shortcuts import render
from accounts.models import User


def about_us(request):
    if request.method == 'GET':
        users = User.objects.all()
        return render(request , 'about_us.html' , { 'users' : users })
    return HttpResponse('only method GET :)')
