from django.conf import settings
from django.db import models


class TrainingReportExport(models.Model):
    exported_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="training_report_exports",
    )
    exported_at = models.DateTimeField(auto_now_add=True)

    # Şimdilik CSV üretiyoruz, ileride xlsx/pdf ekleyebilirsin
    export_format = models.CharField(max_length=16, default="csv")

    row_count = models.PositiveIntegerField(default=0)

    # İstersen filtre/opsiyonları kaydetmek için
    filters = models.JSONField(default=dict, blank=True)

    class Meta:
        ordering = ["-exported_at"]

    def __str__(self) -> str:
        username = getattr(self.exported_by, "username", "unknown")
        return f"{self.exported_at:%Y-%m-%d %H:%M} - {username} ({self.row_count} rows)"

