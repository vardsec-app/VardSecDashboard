from django.urls import path
from . import views

urlpatterns = [
    path("", views.user_login, name="users_root"),
    path('login/', views.user_login, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('start-test/', views.start_test, name='start_test'),
    path('micro-trainings/', views.micro_trainings, name='micro_trainings'),
]