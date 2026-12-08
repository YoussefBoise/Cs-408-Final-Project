from django.contrib import messages
from django.contrib.auth import get_user_model, login
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db import transaction
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .access import business_access
from .forms import (
    OwnerRegistrationForm,
    BusinessSetupForm,
    AddTeamMemberForm,
)
from .models import BusinessMembership


def register(request):
    if request.user.is_authenticated:
        return redirect("home")

    user_form = OwnerRegistrationForm(
        request.POST or None,
        prefix="user",
    )

    business_form = BusinessSetupForm(
        request.POST or None,
        prefix="business",
    )

    if request.method == "POST":
        if user_form.is_valid() and business_form.is_valid():
            with transaction.atomic():
                user = user_form.save()
                business = business_form.save()

                BusinessMembership.objects.create(
                    user=user,
                    business=business,
                    role="owner",
                )

            login(request, user)
            request.session["active_business_id"] = business.pk

            return redirect("home")

    return render(
        request,
        "accounts/register.html",
        {
            "user_form": user_form,
            "business_form": business_form,
        },
    )


@login_required
def business_setup(request):
    if BusinessMembership.objects.filter(
        user=request.user
    ).exists():
        return redirect("home")

    form = BusinessSetupForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            business = form.save()

            BusinessMembership.objects.create(
                user=request.user,
                business=business,
                role="owner",
            )

        request.session["active_business_id"] = business.pk
        return redirect("home")

    return render(
        request,
        "accounts/business_form.html",
        {
            "form": form,
            "title": "Set Up Your Business",
        },
    )


@business_access("owner")
def business_settings(request):
    form = BusinessSetupForm(
        request.POST or None,
        instance=request.business,
    )

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(
            request,
            "Business settings updated successfully.",
        )
        return redirect("business_settings")

    return render(
        request,
        "accounts/business_form.html",
        {
            "form": form,
            "title": "Business Settings",
        },
    )


@login_required
@require_POST
def switch_business(request):
    membership = BusinessMembership.objects.filter(
        user=request.user,
        business_id=request.POST.get("business_id"),
    ).first()

    if membership is None:
        raise PermissionDenied("Invalid business membership.")

    request.session["active_business_id"] = membership.business_id

    return redirect("home")


@business_access("owner")
def team(request):
    form = AddTeamMemberForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        username = form.cleaned_data["username"]

        user = get_user_model().objects.filter(
            username=username
        ).first()

        if user is None:
            form.add_error(
                "username",
                "No account exists with this username.",
            )

        elif BusinessMembership.objects.filter(
            business=request.business,
            user=user,
        ).exists():
            form.add_error(
                "username",
                "This user is already a member of your business.",
            )

        else:
            BusinessMembership.objects.create(
                user=user,
                business=request.business,
                role=form.cleaned_data["role"],
            )

            messages.success(
                request,
                "Team member added successfully.",
            )

            return redirect("team")

    memberships = BusinessMembership.objects.filter(
        business=request.business
    ).select_related("user").order_by("role", "pk")

    return render(
        request,
        "accounts/team.html",
        {
            "form": form,
            "memberships": memberships,
        },
    )