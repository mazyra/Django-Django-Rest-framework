from django.shortcuts import render, HttpResponse
from .models import Musician, Album
from django.views import View

class Musician_list(View):
    def get(self , request):
        sortedname = Musician.objects.order_by('name')
        list_m = [musician.name for musician in sortedname]
        return HttpResponse(list_m)
