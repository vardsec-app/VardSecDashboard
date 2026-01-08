from django.urls import path
from . import views

urlpatterns = [
    path("", views.admin_dashboard, name="admin_dashboard"),
    path("export-training-report/", views.export_training_report, name="export_training_report"),
]

