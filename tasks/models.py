from django.db import models

# Create your models here.

from django.db import models
from django.core.validators import MinLengthValidator
from django.utils import timezone


class Task(models.Model):

    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        COMPLETED = 'completed', 'Completed'

    class Priority(models.TextChoices):
        LOW = 'low', 'Low'
        MEDIUM = 'medium', 'Medium'
        HIGH = 'high', 'High'

    title = models.CharField(max_length=200,validators=[MinLengthValidator(3)])
    description = models.TextField(blank=True,default='')
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
        )
    priority = models.CharField(
        max_length=10,
        choices=Priority.choices,
        default=Priority.MEDIUM
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    due_date = models.DateTimeField(
        null=True,
        blank=True
    )

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']
