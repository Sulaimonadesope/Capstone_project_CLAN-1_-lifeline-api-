from django.urls import path
from .views import (
    dashboard,
    alerts,
    facilities,
    landing,
    users,
    sos,
    home,
    UserLoginView,
    SignUpView,
)
from django.contrib.auth.views import LogoutView

urlpatterns = [
    # Public landing page
    path("", landing, name="landing"),

    # Citizen
    path("home/", home, name="home"),

    # Admin/Responder
    path("dashboard/", dashboard, name="dashboard"),
    path("alerts/", alerts, name="dashboard-alerts"),
    path("facilities/", facilities, name="dashboard-facilities"),
    path("users/", users, name="dashboard-users"),

    # Public SOS
    path("sos/", sos, name="dashboard-sos"),

    # Authentication
    path("login/", UserLoginView.as_view(), name="login"),
    path("signup/", SignUpView.as_view(), name="signup"),
    path("logout/", LogoutView.as_view(next_page="landing"), name="logout"),
]