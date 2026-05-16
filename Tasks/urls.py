from django.urls import path
from . import views

app_name = 'Tasks'

urlpatterns = [
    path('/', views.tasks_list, name='tasks_list'),
    path('<int:id>/', views.task_details , name='task_details'),
    path('create/', views.create_task, name='create_task'),
    path('<int:id>/edit',views.edit_task,name="edit_task"),
    path('<int:id>/delete',views.delete_task,name="delete_task")
]