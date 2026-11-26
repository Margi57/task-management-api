
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import ValidationError

from .serializers import TaskSerializer
from .service import TaskService
from .models import Task


class TaskAPIView(APIView):

    def get(self, request, pk=None):

        if pk is not None:
            task = TaskService.get_task(pk)
            serializer = TaskSerializer(task)

            return Response({'message': 'Task fetch successfully.','data': serializer.data}, status=status.HTTP_200_OK)

        filters = {
            'status': request.query_params.get('status'),
            'priority': request.query_params.get('priority'),
            'search': request.query_params.get('search'),
        }

        tasks = TaskService.get_all_tasks(filters)
        serializer = TaskSerializer(tasks, many=True)
        return Response({
            'message': 'Tasks fetch successfully.',
            'count': len(serializer.data),
            'data': serializer.data
        }, status=status.HTTP_200_OK)

    def post(self, request, pk=None):
        if pk is not None:
            return Response({'message': 'Post is not allowed for a task id'}, status=status.HTTP_405_METHOD_NOT_ALLOWED)

        serializer = TaskSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        task = TaskService.create_task(
            serializer.validated_data
        )

        return Response({'message': 'Task created successfully','data': TaskSerializer(task).data}, status=status.HTTP_201_CREATED)

   

    def patch(self, request, pk=None):

        if pk is None:
            return Response({
                'message': 'Task id is required'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        task = TaskService.get_task(pk)

        serializer = TaskSerializer(
            task,
            data=request.data,
            partial=True
        )

        serializer.is_valid(raise_exception=True)

        updated_task = TaskService.update_task(
            task,
            serializer.validated_data
        )

        return Response({
            'message': 'Task updated successfully',
            'data': TaskSerializer(updated_task).data
        }, status=status.HTTP_200_OK)

    def delete(self, request, pk=None):

        if pk is None:
            return Response({'message': 'Task id is required'}, status=status.HTTP_400_BAD_REQUEST)

        task = TaskService.get_task(pk)
        TaskService.delete_task(task)

        return Response({'message': 'Task deleted successfully'}, status=status.HTTP_200_OK)


class TaskStatusAPIView(APIView):

    def patch(self, request, pk):

        task = TaskService.get_task(pk)
        new_status = request.data.get('status')
        if new_status not in Task.Status.values:
            raise ValidationError({
                'status': 'Status must be pending or completed.'
            })

        task = TaskService.update_status(
            task,
            new_status
        )

        return Response({
            'message': 'Task status updated successfully.',
            'data': TaskSerializer(task).data
        }, status=status.HTTP_200_OK)
