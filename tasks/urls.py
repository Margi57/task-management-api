
from django.urls import path

from .views import TaskAPIView, TaskStatusAPIView


urlpatterns = [

    path('tasks/',TaskAPIView.as_view(),name='task-list-create'),
    path('tasks/<int:pk>/',TaskAPIView.as_view(),name='task-detail'),
    path('tasks/<int:pk>/status/',TaskStatusAPIView.as_view(),name='task-status'),

]
