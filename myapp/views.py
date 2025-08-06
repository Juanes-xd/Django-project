from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from .models import Project, Task
# Create your views here.

def index(request):
    title = "Welcome to MyApp"
    return render(request, 'index.html', {'title': title})

def home(request, name):
    return HttpResponse(f"<h1>Hello, {name}!</h1>")

def projects(request):
    projects = Project.objects.values()
    return render(request, 'projects.html', {'projects': projects})

def tasks(request,id):
    tasks = Task.objects.all()
    return render(request, 'tasks.html', {'tasks': tasks})
