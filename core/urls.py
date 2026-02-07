from django.contrib import admin
from django.urls import path, include
from reports.views import submit_report, home, analytics_dashboard, analytics_api
from api.views import ReportListAPI
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('', home, name='home'),
    path('admin/', admin.site.urls),
    path('submit/', submit_report, name='submit'),
    path('api/reports/', ReportListAPI.as_view()),
    path('analytics/', analytics_dashboard, name='analytics'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('api/analytics/', analytics_api),

]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)