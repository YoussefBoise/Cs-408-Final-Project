from functools import wraps

from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect

from .models import BusinessMembership


def get_active_membership(request):
    if not request.user.is_authenticated:
        return None

    memberships = BusinessMembership.objects.select_related(
        "business"
    ).filter(user=request.user)

    selected_id = request.session.get("active_business_id")

    membership = None

    if selected_id:
        membership = memberships.filter(
            business_id=selected_id
        ).first()

    if membership is None:
        membership = memberships.order_by("pk").first()

    return membership


def business_context(request):
    context = {
        "support_email": getattr(
            settings,
            "SUPPORT_EMAIL",
            "",
        ),
    }

    if not request.user.is_authenticated:
        return context

    context.update({
        "active_membership": get_active_membership(request),
        "available_memberships": BusinessMembership.objects.filter(
            user=request.user
        ).select_related("business"),
    })

    return context


def business_access(*allowed_roles):
    def decorator(view):
        @login_required
        @wraps(view)
        def wrapped(request, *args, **kwargs):
            membership = get_active_membership(request)

            if membership is None:
                return redirect("business_setup")

            if membership.role not in allowed_roles:
                raise PermissionDenied(
                    "You do not have permission to access this page."
                )

            request.business = membership.business
            request.membership = membership

            return view(request, *args, **kwargs)

        return wrapped

    return decorator