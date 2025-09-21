from django.urls import path
from . import views


urlpatterns = [
    path('', views.main, name='main'),
    path('task/<int:pk>', views.task_detail, name='task-detail'),
    path('task_create/', views.task_create, name='task-create'),
    path('task_update/<int:pk>/', views.task_update, name='task-update'),
    path('task_delete/<int:pk>/', views.task_delete, name='task-delete'),
    path('register/', views.register_page, name='register'),
    path('login/', views.login_page, name='login'),
    path('logout/', views.logout_page, name='logout'),
    path('profile/', views.profile_page, name='profile'),
]