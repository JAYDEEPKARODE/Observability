from rest_framework import serializers
from .models import InfoLog


class InfoLogSerializer(serializers.ModelSerializer):

    class Meta:
        model = InfoLog
        fields = [
            "id",
            "trace_id",
            "user_id",
            "service",
            "endpoint",
            "method",
            "status",
            "status_code",
            "message",
            "error_type",
            "error_message",
            "created_at"
        ]