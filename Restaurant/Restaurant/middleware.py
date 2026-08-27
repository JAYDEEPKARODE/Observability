import uuid
from django.utils.deprecation import MiddlewareMixin
from Restaurant import settings


class AuthMiddleware(MiddlewareMixin):

    def process_request(self, request):

        protected_paths = [
            "/api/createorder/","/api/getorderanddeliverorder/",
        ]

        if request.path not in protected_paths:
            return None

        trace_id = str(uuid.uuid4())
        user_id = 101

        request.trace_id = trace_id
        request.user_id = user_id

        return None