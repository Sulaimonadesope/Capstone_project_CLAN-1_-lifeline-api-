from django.shortcuts import render
from .models import Agency


def agency_list(request):
    agencies = Agency.objects.all()

    return render(
        request,
        "agencies/list.html",
        {
            "agencies": agencies
        }
    )