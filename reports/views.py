from django.db.models import Count
from django.shortcuts import render, redirect
from django.http import JsonResponse
from .forms import ReportForm
from datetime import timedelta
from django.utils.timezone import now
from django.contrib.auth.decorators import login_required
from .models import Report


@login_required
def home(request):
    return render(request, "index.html")


@login_required
def submit_report(request):
    if request.method == 'POST':
        form = ReportForm(request.POST, request.FILES)
        if form.is_valid():
            report = form.save(commit=False)
            report.user = request.user
            report.save()
            return redirect('submit')
    else:
        form = ReportForm()


    return render(request, 'submit_report.html', {'form': form})


@login_required
def analytics_dashboard(request):
    total_reports = Report.objects.count()

    reports_today = Report.objects.filter(
        created_at__date=now().date()
    ).count()

    reports_with_photos = Report.objects.filter(
        photo__isnull=False
    ).count()

    reports_by_user = (
        Report.objects.values("user__username")
        .annotate(total=Count("id"))
    )

    recent_reports = Report.objects.order_by("-created_at")[:5]

    context = {
        "total_reports": total_reports,
        "reports_today": reports_today,
        "reports_with_photos": reports_with_photos,
        "reports_by_user": reports_by_user,
        "recent_reports": recent_reports,
    }

    return render(request, "analytics.html", context)

@login_required
def analytics_api(request):
    data = {
        "total_reports": Report.objects.count(),
        "reports_today": Report.objects.filter(
            created_at__date=now().date()
        ).count(),
        "reports_with_photos": Report.objects.filter(
            photo__isnull=False
        ).count(),
        "reports_by_user": list(
            Report.objects.values("user__username")
            .annotate(total=Count("id"))
        ),
    }
    return JsonResponse(data)

def analytics_api(request):
    data = {
        "total_reports": Report.objects.count(),
        "reports_today": Report.objects.filter(
            created_at__date=now().date()
        ).count(),
        "reports_with_photos": Report.objects.filter(
            photo__isnull=False
        ).count(),
        "reports_by_user": list(
            Report.objects.values("user__username")
            .annotate(total=Count("id"))
        ),
    }
    return JsonResponse(data)
