from django.urls import path
from .views import DeliveryAPIView

urlpatterns = [
    path("delivery/", DeliveryAPIView.as_view(), name="delivery"),
]