from django.shortcuts import render, redirect
from users.models import User
from alert.models import Alert
from facilities.models import Facility
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.views.generic import CreateView
from django.urls import reverse_lazy 
from users.forms import CustomUserCreationForm
from .decorator import responder_required


@responder_required
def dashboard(request):
    context = {
        "total_alerts": Alert.objects.count(),
        "pending_alerts": Alert.objects.filter(status="pending").count(),
        "accepted_alerts": Alert.objects.filter(status="accepted").count(),
        "resolved_alerts": Alert.objects.filter(status="resolved").count(),
        "total_facilities": Facility.objects.count(),
        "total_users": User.objects.count(),
    }
    return render(request, "dashboard/dashboard.html", context)

@responder_required
def alerts(request):
    alerts = Alert.objects.all().order_by("-id")

    return render(
        request,
        "dashboard/alerts.html",
        {"alerts": alerts},
    )
@responder_required
def facilities(request):
    facilities = Facility.objects.all()

    return render(
        request,
        "dashboard/facilities.html",
        {
            "facilities": facilities,
        },
    )
@responder_required
def users(request):
    users = User.objects.all().order_by("-date_joined")

    return render(
        request,
        "dashboard/users.html",
        {
            "users": users,
        },
    )

@login_required
def home(request):
    alerts = Alert.objects.filter(user=request.user).order_by("-created_at")

    context = {
        "alerts": alerts,
    }

    return render(request, "dashboard/home.html", context)

def sos(request):

      if request.method == "POST":

        Alert.objects.create(
            user=request.user if request.user.is_authenticated else None,
            full_name=request.POST.get("full_name", ""),
            phone=request.POST.get("phone", ""),
            message=request.POST.get("message"),
        )

        return redirect("landing")

      return render(request, "dashboard/sos.html")

def landing(request):
    return render(request, "dashboard/landing.html")



class UserLoginView(LoginView):
    template_name = "dashboard/login.html"

    def get_success_url(self):

        if self.request.user.role == "citizen":
            return reverse_lazy("home")

        return reverse_lazy("dashboard")


class SignUpView(CreateView):
    form_class = CustomUserCreationForm
    template_name = "dashboard/signup.html"
    success_url = reverse_lazy("login")


# def login_redirect(request):

# #     if request.user.role == "citizen":
# #         return redirect("home")

# #     return redirect("dashboard")
