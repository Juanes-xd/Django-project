from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('home/<str:name>/', views.home, name='named_home'),
    path('projects/', views.projects, name='projects'),
    path('tasks/', views.tasks, name='tasks'),
]
