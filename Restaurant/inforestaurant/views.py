from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .helper import save_log
from .response import ResponseData
from .tasks import send_order_confirmation_email,send_order_email_normal,send_order_email_celery
import time

# normal
# class CreateOrderAPIView(APIView):

#     def post(self, request):

#         start_time = time.time()

#         res = ResponseData()

#         trace_id = request.trace_id
#         user_id = request.user_id

#         try:

#             order_data = {
#                 "order_id": 1001,
#                 "user_id": user_id,
#                 "item": "Pizza",
#                 "quantity": 2,
#                 "amount": 500
#             }

#             send_order_email_normal(order_data)

#             save_log(
#                 trace_id=trace_id,
#                 user_id=user_id,
#                 service="restaurant",
#                 endpoint="/api/createorder/",
#                 method="POST",
#                 log_status="SUCCESS",
#                 status_code=201,
#                 message="Order created successfully"
#             )

#             end_time = time.time()

#             print(
#                 f"TOTAL API TIME Normal: "
#                 f"{end_time - start_time:.2f} seconds"
#             )

#             res.status = True
#             res.message = "Order created successfully"
#             res.trace_id = trace_id
#             res.user_id = user_id
#             res.data = order_data

#             return Response(
#                 res.convertToJSON(),
#                 status=status.HTTP_201_CREATED
#             )

#         except Exception as e:

#             return Response(
#                 {
#                     "status": False,
#                     "error": str(e)
#                 },
#                 status=status.HTTP_500_INTERNAL_SERVER_ERROR
#             )


# with celery
class CreateOrderAPIView(APIView):

    def post(self, request):

        start_time = time.time()

        res = ResponseData()

        trace_id = request.trace_id
        user_id = request.user_id

        try:

            order_data = {
                "order_id": 1001,
                "user_id": user_id,
                "item": "Pizza",
                "quantity": 2,
                "amount": 500
            }

            send_order_email_celery.delay(order_data)

            save_log(
                trace_id=trace_id,
                user_id=user_id,
                service="restaurant",
                endpoint="/api/createorder/",
                method="POST",
                log_status="SUCCESS",
                status_code=201,
                message="Order created successfully"
            )

            end_time = time.time()

            print(
                f"TOTAL API TIME WITH CELERY: "
                f"{end_time - start_time:.4f} seconds"
            )

            res.status = True
            res.message = "Order created successfully"
            res.trace_id = trace_id
            res.user_id = user_id
            res.data = order_data

            return Response(
                res.convertToJSON(),
                status=status.HTTP_201_CREATED
            )

        except Exception as e:

            return Response(
                {
                    "status": False,
                    "error": str(e)
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

        ################################

# class CreateOrderAPIView(APIView):
#     def post(self, request):
#         res = ResponseData()
#         trace_id = request.trace_id
#         user_id = request.user_id

#         try:
#             order_data = {
#                 "order_id": 1001,
#                 "user_id": user_id,
#                 "item": "Pizza",
#                 "quantity": 2,
#                 "amount": 500
#             }

#             save_log(
#                 trace_id=trace_id,
#                 user_id=user_id,
#                 service="restaurant",
#                 endpoint="/api/createorder/",
#                 method="POST",
#                 log_status="SUCCESS",
#                 status_code=201,
#                 message="Order created successfully"
#             )
#             send_order_confirmation_email.delay(order_data)
#             # a = 10/0
#             res.status = True
#             res.message = "Order created successfully"
#             res.trace_id = trace_id
#             res.user_id = user_id
#             res.data = order_data
#             return Response(res.convertToJSON(), status=status.HTTP_201_CREATED)

#         except Exception as e:
#             save_log(
#                 trace_id=trace_id,
#                 user_id=user_id,
#                 service="restaurant",
#                 endpoint="/api/createorder/",
#                 method="POST",
#                 log_status="ERROR",
#                 status_code=500,
#                 message="Order creation failed",
#                 error_type=type(e).__name__,
#                 error_message=str(e)
#             )
            

#             res = ResponseData()
#             res.status = False
#             res.message = "Order creation failed"
#             res.trace_id = trace_id
#             res.user_id = user_id
#             res.error = str(e)
#             return Response(res.convertToJSON(), status=status.HTTP_500_INTERNAL_SERVER_ERROR)


import requests
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


class GetOrderAndDeliverOrderAPIView(APIView):

    def get(self, request):
        res = ResponseData()
        trace_id = request.trace_id
        user_id = request.user_id

        try:
            order_data = {
                "order_id": 1001,
                "user_id": user_id,
                "item": "Pizza",
                "quantity": 2,
                "amount": 500
            }

            headers = {
                "X-Trace-ID": trace_id,
                "X-User-ID": str(user_id)
            }

            delivery_response = requests.post(
                "http://delivery:8002/api/delivery/",
                json=order_data,
                headers=headers,
                timeout=5
            )

            delivery_response.raise_for_status()

            delivery_data = delivery_response.json()

            save_log(
                trace_id=trace_id,
                user_id=user_id,
                service="restaurant",
                endpoint="/api/getorderanddeliverorder/",
                method="GET",
                log_status="SUCCESS",
                status_code=200,
                message="Order fetched and sent for delivery successfully"
            )

            res.status = True
            res.message = "Order fetched and sent for delivery successfully"
            res.trace_id = trace_id
            res.user_id = user_id
            res.data = {
                "order": order_data,
                "delivery": delivery_data
            }

            return Response(res.convertToJSON(), status=status.HTTP_200_OK)

        except requests.exceptions.RequestException as e:

            save_log(
                trace_id=trace_id,
                user_id=user_id,
                service="restaurant",
                endpoint="/api/getorderanddeliverorder/",
                method="GET",
                log_status="ERROR",
                status_code=500,
                message="Failed to send order for delivery",
                error_type=type(e).__name__,
                error_message=str(e)
            )

            res = ResponseData()
            res.status = False
            res.message = "Failed to send order for delivery"
            res.trace_id = trace_id
            res.user_id = user_id
            res.error = str(e)

            return Response(res.convertToJSON(), status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        except Exception as e:

            save_log(
                trace_id=trace_id,
                user_id=user_id,
                service="restaurant",
                endpoint="/api/getorderanddeliverorder/",
                method="GET",
                log_status="ERROR",
                status_code=500,
                message="Failed to get and deliver order",
                error_type=type(e).__name__,
                error_message=str(e)
            )

            res = ResponseData()
            res.status = False
            res.message = "Failed to get and deliver order"
            res.trace_id = trace_id
            res.user_id = user_id
            res.error = str(e)

            return Response(res.convertToJSON(), status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        
        