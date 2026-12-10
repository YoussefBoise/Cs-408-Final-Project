
import logging
from uuid import uuid4

from django.core.cache import cache
from django.db import connection
from django.http import JsonResponse
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_safe


logger = logging.getLogger(__name__)


@never_cache
@require_safe
def health_check(request):
    """Check application database and cache availability."""

    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()

        key = f"health_check_{uuid4().hex}"

        cache.set(key, "working", timeout=10)

        if cache.get(key) != "working":
            raise RuntimeError("Cache check failed")

        cache.delete(key)

    except Exception as error:
        logger.error(
            "Health check failed: %s",
            type(error).__name__,
        )

        return JsonResponse(
            {"status": "unavailable"},
            status=503,
        )

    return JsonResponse(
        {"status": "healthy"},
        status=200,
    )
