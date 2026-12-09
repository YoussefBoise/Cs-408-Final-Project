from django.shortcuts import redirect, render
from django.utils import timezone
from django.views.decorators.http import (
    require_GET,
    require_http_methods,
)

from .forms import ConsultationRequestForm


@require_http_methods(["GET", "POST"])
def consultation_request(request):
    form = ConsultationRequestForm(
        request.POST or None
    )

    if request.method == "POST" and form.is_valid():

        # Honeypot: don't save obvious automated submissions.
        if form.cleaned_data.get("website"):
            return redirect("support_thanks")

        now = int(timezone.now().timestamp())

        last_sent = int(
            request.session.get(
                "last_support_request_at", 0
            )
        )

        # Basic per-session spam prevention.
        if now - last_sent < 60:
            form.add_error(
                None,
                "Please wait one minute before sending another request."
            )
        else:
            form.save()

            request.session["last_support_request_at"] = now

            return redirect("support_thanks")

    return render(
        request,
        "support/request.html",
        {"form": form},
    )


@require_GET
def thanks(request):
    return render(
        request,
        "support/thanks.html",
    )