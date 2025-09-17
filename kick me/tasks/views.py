from django.views.decorators.csrf import csrf_exempt
from django.http.response import HttpResponse
from .models import Task


@csrf_exempt
def list_create_tasks(request):
    if request.method == 'POST':
        task = str (request.POST.get('task') or "")
        new = Task.objects.create(name = task)
        return HttpResponse(f"Task Created: '{new}'")
