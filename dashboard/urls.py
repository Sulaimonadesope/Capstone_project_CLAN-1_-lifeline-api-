from django.urls import path
from . import views
from .views import UserLoginView, SignUpView
from django.contrib.auth.views import LogoutView


urlpatterns = [
    # ================= PUBLIC =================
    path('', views.landing, name='landing'),

    # ================= CITIZEN =================
    path('home/', views.home, name='home'),
    path('my-alerts/', views.my_alerts, name='my-alerts'),
    path('sos/', views.sos, name='dashboard-sos'),

    # ================= RESPONDER SHELL =================
    path('dashboard/', views.dashboard, name='dashboard'),

    # ================= AJAX PARTIALS =================
    path('dashboard/analytics-partial/', views.analytics_partial, name='analytics-partial'),
    path('dashboard/alerts-partial/', views.alerts_partial, name='alerts-partial'),
    path('dashboard/facilities-partial/', views.facilities_partial, name='facilities-partial'),
    path('dashboard/users-partial/', views.users_partial, name='users-partial'),
    path("home-partial/", views.home_partial,name="home-partial",),
    path("my-alerts-partial/",views.my_alerts_partial,name="my-alerts-partial",),
    path("nearby-facilities-partial/",views.nearby_facilities_partial,name="nearby-facilities-partial",),
    path("citizen-profile-partial/",views.citizen_profile_partial,name="citizen-profile-partial",),
    path("edit-profile-partial/",views.edit_profile_partial,name="edit-profile-partial",),

    # ================= AUTH =================
    path('login/', UserLoginView.as_view(), name='login'),
    path('signup/', SignUpView.as_view(), name='signup'),
    path('logout/', LogoutView.as_view(next_page='landing'), name='logout'),


# ================= ALERT ACTIONS =================
    path('dashboard/alerts/<int:alert_id>/accept/',
    views.accept_alert,
    name='accept-alert'
    ),

    path(
    'dashboard/alerts/<int:alert_id>/resolve/',
    views.resolve_alert,
    name='resolve-alert'
    ),

    path(
    "alerts/<int:alert_id>/assign/",
    views.assign_alert,
    name="assign-alert",
    ),

    path(
    "my-alerts/<int:pk>/",
    views.alert_detail,
    name="dashboard-alert-detail",
    ),
    
    path(
    "profile/edit/",
    views.edit_profile,
    name="edit-profile",
    ),
    
    path(
    "logout/",
    views.logout_view,
    name="logout",
    ),
]
# urlpatterns = [
#     # Public landing page
#     path("", landing, name="landing"),

#     # Citizen
#     path("home/", home, name="home"),

#     # Admin/Responder
#     # path("dashboard/", views.dashboard, name='dashboard'),
#     # path("alerts/", alerts, name="dashboard-alerts"),
#     # path("facilities/", facilities, name="dashboard-facilities"),
#     # path("users/", users, name="dashboard-users"),
#     # AJAX partials    
#     path('dashboard/analytics-partial/', views.analytics_partial, name='analytics-partial'),
#     path('dashboard/alerts-partial/', views.alerts_partial, name='alerts-partial'),
#     path('dashboard/facilities-partial/', views.facilities_partial, name='facilities-partial'),
#     path('dashboard/users-partial/', views.users_partial, name='users-partial'),
#     path("my-alerts/", my_alerts, name="my-alerts"),

#     # Public SOS
#     path("sos/", sos, name="dashboard-sos"),

#     # Authentication
#     path("login/", UserLoginView.as_view(), name="login"),
#     path("signup/", SignUpView.as_view(), name="signup"),
#     path("logout/", LogoutView.as_view(next_page="landing"), name="logout"),
# ]