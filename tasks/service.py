
from django.shortcuts import get_object_or_404
from django.db import transaction

from .models import Task
from django.db.models import Q

class TaskService:

    @staticmethod
    def get_all_tasks(filters=None):

        queryset = Task.objects.all()

        if not filters:
            return queryset

        status_value = filters.get('status')
        priority = filters.get('priority')
        search = filters.get('search')

        if status_value:
            queryset = queryset.filter(status=status_value)

        if priority:
            queryset = queryset.filter(priority=priority)

        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(description__icontains=search)
            )

        return queryset

    @staticmethod
    def get_task(task_id):

        return get_object_or_404(
            Task,
            id=task_id
        )

    @staticmethod
    @transaction.atomic
    def create_task(validated_data):
        task = Task.objects.create(**validated_data)
        return task

    @staticmethod
    @transaction.atomic
    def update_task(task, validated_data):

        for field, value in validated_data.items():
            setattr(task, field, value)

        task.save()

        return task

    @staticmethod
    @transaction.atomic
    def delete_task(task):
        task.delete()

    @staticmethod
    @transaction.atomic
    def update_status(task, new_status):
        task.status = new_status
        task.save(update_fields=['status'])

        return task
