from django.shortcuts import render

# Create your views here.
from rest_framework.generics import ListAPIView
from reports.models import Report
from .serializers import ReportSerializer


class ReportListAPI(ListAPIView):
    queryset = Report.objects.all()
    serializer_class = ReportSerializer
