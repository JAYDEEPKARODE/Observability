from django.urls import path
from .views import InfoLogAPIView

urlpatterns = [
    path("log/", InfoLogAPIView.as_view(), name="save-log"),
]