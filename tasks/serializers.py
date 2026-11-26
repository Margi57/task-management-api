
from rest_framework import serializers
from django.utils import timezone

from .models import Task


class TaskSerializer(serializers.ModelSerializer):

    class Meta:
        model = Task

        fields = [
            'id',
            'title',
            'description',
            'status',
            'priority',
            'created_at',
            'due_date',
        ]

        read_only_fields = [
            'id',
            'created_at',
        ]

    def validate_title(self, value):

        value = value.strip()

        if not value:
            raise serializers.ValidationError("Title cannot be empty.")

        if len(value) < 3:
            raise serializers.ValidationError("Title must contain at least 3 characters.")

        return value

    def validate_due_date(self, value):

        if value and value < timezone.now():
            raise serializers.ValidationError("Due date cannot be in the past")

        return value

    def validate(self, attrs):

        instance = self.instance
        status_value = attrs.get('status',instance.status if instance else Task.Status.PENDING)

        if status_value not in Task.Status.values:
            raise serializers.ValidationError({'status': 'Invalid task status'})

        return attrs
