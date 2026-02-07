from django.db import models
from django.conf import settings


class Report(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    location = models.CharField(max_length=255)
    activity = models.CharField(max_length=255)
    description = models.TextField()
    photo = models.ImageField(upload_to='reports/')
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f"{self.activity} - {self.location}"