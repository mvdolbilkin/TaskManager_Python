from rest_framework import serializers
from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    """
    Сериализатор для модели Task.
    Используется в REST API.
    """
    class Meta:
        model = Task
        fields = '__all__'
