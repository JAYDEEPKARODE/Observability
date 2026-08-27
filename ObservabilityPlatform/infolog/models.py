from django.db import models


class InfoLog(models.Model):

    trace_id = models.CharField(max_length=100)
    user_id = models.IntegerField()
    service = models.CharField(max_length=100)
    endpoint = models.CharField(max_length=255)
    method = models.CharField(max_length=20)
    status = models.CharField(max_length=20)
    status_code = models.IntegerField()
    message = models.TextField()
    error_type = models.CharField(max_length=100, null=True, blank=True)
    error_message = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.service} - {self.endpoint} - {self.status}"