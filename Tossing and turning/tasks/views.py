from django.http.response import HttpResponse

from .models import Task
def list_create_tasks(request):
    if request.method == 'GET':
        tasks = Task.objects.all().order_by('name')
        response = '\n'.join(task.name for task in tasks)
        return HttpResponse(response , content_type = "text/plain")


def count_tasks(request):
    if request.method == 'GET':
        task_count = Task.objects.count()
        return HttpResponse(f"You have '{task_count}' tasks to")
