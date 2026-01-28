from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from rest_framework import viewsets

from .models import Task
from .serializers import TaskSerializer


# --- Web Views (Django Templates) ---

class TaskListView(ListView):
    """Отображение списка задач."""
    model = Task
    template_name = 'tasks/task_list.html'
    context_object_name = 'tasks'


class TaskCreateView(CreateView):
    """Создание новой задачи."""
    model = Task
    template_name = 'tasks/task_form.html'
    fields = ['title', 'description', 'status', 'due_date']
    success_url = reverse_lazy('task-list')


class TaskUpdateView(UpdateView):
    """Редактирование задачи."""
    model = Task
    template_name = 'tasks/task_form.html'
    fields = ['title', 'description', 'status', 'due_date']
    success_url = reverse_lazy('task-list')


class TaskDeleteView(DeleteView):
    """Удаление задачи."""
    model = Task
    template_name = 'tasks/task_confirm_delete.html'
    success_url = reverse_lazy('task-list')


# --- API Views (Django REST Framework) ---

class TaskViewSet(viewsets.ModelViewSet):
    """
    API endpoint для управления задачами.
    Поддерживает GET, POST, PUT, PEATCH, DELETE.
    """
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
