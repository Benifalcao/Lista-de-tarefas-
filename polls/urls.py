from django.urls import path
from . import views

urlpatterns = [
    path('', views.task_list, name='task_list'),
    path('create/', views.task_create, name='task_create'),
    path('category/create/', views.category_create, name='category_create'),
    path('tag/nova/', views.tag_create, name='tag_create'),
    path('task/<int:pk>/delete/', views.task_delete, name='task_delete'), # Nova rota de exclusão
]

