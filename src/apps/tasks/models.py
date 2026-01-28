from django.db import models


class Task(models.Model):
    """
    Модель задачи.
    Содержит заголовок, описание, статус и сроки выполнения.
    """
    STATUS_CHOICES = [
        ('new', 'Новая'),
        ('in_progress', 'В работе'),
        ('completed', 'Завершена'),
    ]

    title = models.CharField("Заголовок", max_length=200)
    description = models.TextField("Описание", blank=True)
    status = models.CharField("Статус", max_length=20, choices=STATUS_CHOICES, default='new')
    due_date = models.DateTimeField("Срок выполнения", null=True, blank=True)
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)

    class Meta:
        verbose_name = "Задача"
        verbose_name_plural = "Задачи"
        ordering = ['-created_at']

    def __str__(self):
        return self.title
