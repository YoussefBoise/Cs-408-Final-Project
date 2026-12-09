from django.urls import path

from . import views


urlpatterns = [
    path(
        "request/",
        views.consultation_request,
        name="support_request",
    ),
    path(
        "thanks/",
        views.thanks,
        name="support_thanks",
    ),
]