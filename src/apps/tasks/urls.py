from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TaskListView, TaskCreateView, TaskUpdateView, TaskDeleteView, TaskViewSet

# Роутер для API
router = DefaultRouter()
router.register(r'api/tasks', TaskViewSet)

urlpatterns = [
    # Web интерфейс
    path('', TaskListView.as_view(), name='task-list'),
    path('create/', TaskCreateView.as_view(), name='task-create'),
    path('<int:pk>/update/', TaskUpdateView.as_view(), name='task-update'),
    path('<int:pk>/delete/', TaskDeleteView.as_view(), name='task-delete'),

    # API
    path('', include(router.urls)),
]
