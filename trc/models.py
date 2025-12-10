from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Task(models.Model):
    STATUS_CHOICES = [
        ('to do', 'To Do'),
        ('in progress', 'In Progress'),
        ('completed', 'Completed'),
    ]
    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
    ]
    title = models.CharField(max_length=200, verbose_name="назва завдання")
    description = models.TextField(verbose_name="опис завдання", blank=True, null=True) 
    dead_line = models.DateTimeField(verbose_name="дедлайн", blank=True, null=True)
    status = models.CharField(choices=STATUS_CHOICES, max_length=20, default='to do', verbose_name="статус завдання")
    priority = models.CharField(choices=PRIORITY_CHOICES, max_length=20, default='low', verbose_name="пріоритет завдання")
    completed = models.BooleanField(default=False, verbose_name="завдання виконано")
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="tasks", verbose_name="автор завдання")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="дата створення")

    def __str__(self):
        return self.title