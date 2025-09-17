from django.urls import path
from .views import register , request_test

urlpatterns = [
    path('register/', register),
    path('profile/' , request_test),
]
