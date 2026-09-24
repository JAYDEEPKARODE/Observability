from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from infolog.models import InfoLog

from .serializers import InfoLogSerializer
from .response import ResponseData


class InfoLogAPIView(APIView):
    def post(self, request):

        try:
            serializer = InfoLogSerializer(data=request.data)
            if not serializer.is_valid():
                res = ResponseData()
                res.status = False
                res.message = "Invalid log data"
                res.error = serializer.errors
                return Response(res.convertToJSON(),status=status.HTTP_400_BAD_REQUEST)

            log = serializer.save()

            res = ResponseData()
            res.status = True
            res.message = "Log saved successfully"
            res.trace_id = log.trace_id
            res.user_id = log.user_id
            res.data = InfoLogSerializer(log).data

            return Response(res.convertToJSON(),status=status.HTTP_201_CREATED)

        except Exception as e:

            res = ResponseData()
            res.status = False
            res.message = "Failed to save log"   
            res.error = str(e)

            return Response(res.convertToJSON(),status=status.HTTP_500_INTERNAL_SERVER_ERROR)

from .gemini_service import explain_error_logs


class ExplainErrorAPIView(APIView):

    def get(self, request, trace_id):
        logs = InfoLog.objects.filter(
            trace_id=trace_id
        ).order_by("created_at")

        if not logs.exists():
            return Response(
                {
                    "message": "No logs found for this Trace ID."
                },
                status=status.HTTP_404_NOT_FOUND
            )

        error_logs = []

        for log in logs:
            error_logs.append(
                {
                    "trace_id": str(log.trace_id),
                    "user_id": log.user_id,
                    "service": log.service,
                    "endpoint": log.endpoint,
                    "method": log.method,
                    "status": log.status,
                    "status_code": log.status_code,
                    "message": log.message,
                    "error_type": log.error_type,
                    "error_message": log.error_message,
                    "created_at": log.created_at.isoformat(),
                }
            )

        try:
            ai_analysis = explain_error_logs(error_logs)

            return Response(
                {
                    "trace_id": str(trace_id),
                    "logs_count": len(error_logs),
                    "analysis": ai_analysis,
                },
                status=status.HTTP_200_OK
            )

        except Exception as error:
            return Response(
                {
                    "message": "Unable to analyze the error logs.",
                    "error": str(error),
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )