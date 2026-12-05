from django.db import models

import datetime
from django.utils import timezone

# Create your models here.
from django.db import models

class Response(models.Model):
    sender_name = models.CharField(max_length=50, default="hi")
    response_data = models.JSONField()
    submitted_date = models.DateTimeField(default=timezone.now())
    viewed = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.sender_name}"
    
class Viewer(models.Model):
    vieweable_time = models.DateTimeField(default=timezone.now())
    currently_viewing_response = models.ForeignKey(Response, default=None, null=True, blank=True, on_delete=models.SET_NULL)

    def __str__(self):
        return f"{self.vieweable_time}"