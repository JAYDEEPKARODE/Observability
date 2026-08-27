from django.urls import path
from .views import CreateOrderAPIView,GetOrderAndDeliverOrderAPIView

urlpatterns = [
    path("createorder/", CreateOrderAPIView.as_view(), name="create-order"),
    path("getorderanddeliverorder/", GetOrderAndDeliverOrderAPIView.as_view(), name="getorderanddeliverorder"),
]