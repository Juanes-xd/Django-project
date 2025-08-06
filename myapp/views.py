from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from .models import Project, Task
# Create your views here.

def index(request):
    return HttpResponse("<h1>Hello, world!</h1>")

def home(request, name):
    return HttpResponse(f"<h1>Hello, {name}!</h1>")

def projects(request):
    projects = list(Project.objects.values())
    return JsonResponse(projects, safe=False)

def tasks(request,id):
    task = Task.objects.get(id=id)
    return HttpResponse(f"<h1>Task: {task.title}</h1><p>{task.description}</p>")
