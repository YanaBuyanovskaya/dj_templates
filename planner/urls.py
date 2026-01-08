from django.urls import path
from .views import day_tasks

urlpatterns = [
    path("tasks/", day_tasks, name="day_tasks"),
]