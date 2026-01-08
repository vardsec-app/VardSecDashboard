from django.contrib import admin
from .models import TrainingReportExport


@admin.register(TrainingReportExport)
class TrainingReportExportAdmin(admin.ModelAdmin):
    list_display = ("exported_at", "exported_by", "export_format", "row_count")
    list_select_related = ("exported_by",)
    ordering = ("-exported_at",)
