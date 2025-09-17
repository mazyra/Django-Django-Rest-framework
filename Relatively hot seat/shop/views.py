from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from .forms import PersonalInformation
from .models import Person
from django.http.response import HttpResponse


@csrf_exempt
def personal_page(request):
    if request.method == 'GET':
        persons = Person.objects.all()
        context = {
            'persons': persons
        }
        return render(request, 'main.html', context)

    elif request.method == 'POST':
        form = PersonalInformation(request.POST)
        if not form.is_valid():
            return HttpResponse("Error" , status=400)
        
        elif form.is_valid():
            person = Person()
            person.full_name = form.cleaned_data['full_name']
            person.gender = form.cleaned_data['gender']
            person.height = form.cleaned_data['height']
            person.age = form.cleaned_data['age']
            person.save()
            return HttpResponse(person , status=201)
    
    return HttpResponse("method is not allowed!")
