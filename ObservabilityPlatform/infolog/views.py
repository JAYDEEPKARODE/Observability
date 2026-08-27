from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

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