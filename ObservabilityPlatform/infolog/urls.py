from django.urls import path
from .views import ExplainErrorAPIView, InfoLogAPIView

urlpatterns = [
    path("log/", InfoLogAPIView.as_view(), name="save-log"),
    path("explain-error/<uuid:trace_id>/",ExplainErrorAPIView.as_view(),name="explain-error"),
]