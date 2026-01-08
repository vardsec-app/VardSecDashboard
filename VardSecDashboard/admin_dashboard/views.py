import csv
from typing import Any, List

from django.contrib.auth.decorators import user_passes_test
from django.http import HttpResponse
from django.shortcuts import render

from users.models import TestResult, TrainingProgress


def is_superadmin(user) -> bool:
    return user.is_authenticated and user.is_superuser


superadmin_required = user_passes_test(is_superadmin, login_url="/admin/login/")


def _safe_float(value: Any, default: float = 0.0) -> float:
    try:
        if value is None:
            return default
        return float(value)
    except (TypeError, ValueError):
        return default


def _safe_completed_percent(progress: Any) -> float:
    """
    TrainingProgress modelinde completed_percent yoksa 500 yememek için:
    - completed_percent varsa onu kullan
    - completed_percentage varsa onu kullan
    - completed_count + total_count varsa hesapla
    - yoksa 0 döndür
    """
    # 1) completed_percent
    val = getattr(progress, "completed_percent", None)
    if callable(val):
        try:
            val = val()
        except TypeError:
            pass
    if val is not None:
        return _safe_float(val, 0.0)

    # 2) alternatif isim
    val = getattr(progress, "completed_percentage", None)
    if callable(val):
        try:
            val = val()
        except TypeError:
            pass
    if val is not None:
        return _safe_float(val, 0.0)

    # 3) hesapla
    completed_count = getattr(progress, "completed_count", None)
    total_count = getattr(progress, "total_count", None)
    if isinstance(completed_count, int) and isinstance(total_count, int) and total_count > 0:
        return round((completed_count * 100) / total_count, 2)

    return 0.0


@superadmin_required
def admin_dashboard(request):
    # Son kayıtlar (UI tarafı için)
    test_results = (
        TestResult.objects.select_related("user")
        .order_by("-id")[:200]
    )

    training_progress = (
        TrainingProgress.objects.select_related("user")
        .order_by("-id")[:200]
    )

    # KPI (toplamlar)
    total_test_results = TestResult.objects.count()
    total_progress_records = TrainingProgress.objects.count()

    # KPI (ortalama skor / ortalama completion)
    # Çok büyük tablo olursa DB-side Avg'a geçeriz; şimdilik basit ve güvenli:
    recent_scores: List[float] = []
    for r in test_results[:100]:
        recent_scores.append(_safe_float(getattr(r, "score", 0), 0.0))

    recent_completions: List[float] = []
    for p in training_progress[:100]:
        recent_completions.append(_safe_completed_percent(p))

    avg_score = round(sum(recent_scores) / len(recent_scores), 2) if recent_scores else "-"
    avg_completion = round(sum(recent_completions) / len(recent_completions), 2) if recent_completions else "-"

    kpi = {
        "total_test_results": total_test_results,
        "avg_score": avg_score,
        "total_progress_records": total_progress_records,
        "avg_completion": avg_completion,
    }

    # Chart: son 10 test score trend
    last10 = list(test_results[:10])
    last10.reverse()
    chart_labels = [f"#{getattr(x, 'id', '')}" for x in last10]
    chart_scores = [getattr(x, "score", 0) for x in last10]

    context = {
        "test_results": test_results,
        "training_progress": training_progress,
        "kpi": kpi,
        "chart_labels": chart_labels,
        "chart_scores": chart_scores,
    }
    return render(request, "admin_dashboard/admin_dashboard.html", context)


@superadmin_required
def export_training_report(request):
    response = HttpResponse(content_type="text/csv; charset=utf-8")
    response["Content-Disposition"] = 'attachment; filename="training_report.csv"'

    writer = csv.writer(response)
    writer.writerow(["Username", "Completed Percent"])

    qs = TrainingProgress.objects.select_related("user").all()

    for progress in qs:
        username = getattr(progress.user, "username", "")
        writer.writerow([username, _safe_completed_percent(progress)])

    return response
