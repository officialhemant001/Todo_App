from django.urls import path
from . import views

app_name = "todo"

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    path('tasks/', views.task_list, name='task_list'),
    path('create/', views.task_create, name='task_create'),
    path('update/<int:pk>/', views.task_update, name='task_update'),
    path('delete/<int:pk>/', views.task_delete, name='task_delete'),

    path('toggle/<int:pk>/', views.toggle_complete, name='toggle_complete'),

    path('bulk-delete/', views.bulk_delete, name='bulk_delete'),
    path('overdue/', views.overdue_tasks, name='overdue_tasks'),
    path('mark-all/', views.mark_all_complete, name='mark_all_complete'),
]