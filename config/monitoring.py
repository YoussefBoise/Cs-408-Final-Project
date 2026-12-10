
import json
import logging
from datetime import datetime, timezone
from time import perf_counter
from uuid import uuid4

from django.utils.deprecation import MiddlewareMixin


logger = logging.getLogger(__name__)


class JsonFormatter(logging.Formatter):
    """Format application monitoring records as JSON."""

    def format(self, record):
        data = {
            "timestamp": datetime.fromtimestamp(
                record.created,
                timezone.utc,
            ).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "event": record.getMessage(),
        }

        for field in (
            "request_id",
            "method",
            "route",
            "status_code",
            "duration_ms",
            "error_type",
        ):
            if hasattr(record, field):
                data[field] = getattr(record, field)

        return json.dumps(data)


class RequestMonitoringMiddleware(MiddlewareMixin):
    """Track request status, timing and server errors."""

    def process_request(self, request):
        request.monitoring_id = uuid4().hex
        request.monitoring_start = perf_counter()

    def process_exception(self, request, exception):
        logger.error(
            "unhandled_exception",
            extra={
                "request_id": request.monitoring_id,
                "error_type": type(exception).__name__,
            },
        )

    def process_response(self, request, response):
        request_id = getattr(
            request,
            "monitoring_id",
            uuid4().hex,
        )

        start = getattr(
            request,
            "monitoring_start",
            perf_counter(),
        )

        match = getattr(request, "resolver_match", None)

        data = {
            "request_id": request_id,
            "method": request.method,
            "route": match.view_name if match else "unresolved",
            "status_code": response.status_code,
            "duration_ms": round(
                (perf_counter() - start) * 1000,
                2,
            ),
        }

        response["X-Request-ID"] = request_id

        if response.status_code >= 500:
            logger.error("server_error", extra=data)

        elif response.status_code >= 400:
            logger.warning("client_error", extra=data)

        else:
            logger.info("request_completed", extra=data)

        return response
