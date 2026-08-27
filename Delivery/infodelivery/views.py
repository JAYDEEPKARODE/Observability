from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from infodelivery.helper import save_log


class DeliveryAPIView(APIView):

    def post(self, request):
        trace_id = None
        user_id = None

        try:
            trace_id = request.META.get("HTTP_X_TRACE_ID")
            user_id = request.META.get("HTTP_X_USER_ID")
            order_data = request.data

            delivery_data = {
                "delivery_id": 5001,
                "order_id": order_data.get("order_id"),
                "user_id": user_id,
                "status": "Preparing for delivery"
            }
            a = 10/0

            save_log(
                trace_id=trace_id,
                user_id=user_id,
                service="delivery",
                endpoint="/api/delivery/",
                method="POST",
                log_status="SUCCESS",
                status_code=201,
                message="Delivery created successfully"
            )

            return Response(
                {
                    "status": True,
                    "message": "Delivery created successfully",
                    "trace_id": trace_id,
                    "user_id": user_id,
                    "data": delivery_data
                },
                status=status.HTTP_201_CREATED
            )

        except Exception as e:

            save_log(
                trace_id=trace_id,
                user_id=user_id,
                service="delivery",
                endpoint="/api/delivery/",
                method="POST",
                log_status="ERROR",
                status_code=500,
                message="Delivery creation failed",
                error_type=type(e).__name__,
                error_message=str(e)
            )

            return Response(
                {
                    "status": False,
                    "message": "Delivery creation failed",
                    "trace_id": trace_id,
                    "user_id": user_id,
                    "error": str(e)
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
        