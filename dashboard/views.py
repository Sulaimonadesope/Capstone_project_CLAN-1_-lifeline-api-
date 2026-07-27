from django.shortcuts import render, redirect
from users.models import User
from alert.models import Alert
from .forms import CitizenProfileForm
from facilities.models import Facility
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.views.generic import CreateView
from django.urls import reverse_lazy 
from users.forms import CustomUserCreationForm
from .decorator import responder_required
from django.contrib import messages
from alert.models import Alert
from facilities.models import Facility
from users.forms import CustomUserCreationForm
from users.models import User
from django.template.loader import render_to_string
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.utils import timezone
from django.views.decorators.http import require_POST
from agencies.models import Agency
from django.shortcuts import get_object_or_404
from django.core.paginator import Paginator


@login_required
@responder_required
def dashboard(request):
    context = {
        'total_alerts': Alert.objects.count(),
        'pending_alerts': Alert.objects.filter(status='pending').count(),
        'accepted_alerts': Alert.objects.filter(status='accepted').count(),
        'resolved_alerts': Alert.objects.filter(status='resolved').count(),
        'total_facilities': Facility.objects.count(),
        'total_users': User.objects.count(),
    }

    return render(
        request,
        'dashboard/dashboard.html',
        context
    )

@login_required
@responder_required
def analytics_partial(request):
    context = {
        'total_alerts': Alert.objects.count(),
        'pending_alerts': Alert.objects.filter(status='pending').count(),
        'accepted_alerts': Alert.objects.filter(status='accepted').count(),
        'resolved_alerts': Alert.objects.filter(status='resolved').count(),
        'total_facilities': Facility.objects.count(),
        'total_users': User.objects.count(),
    }

    html = render_to_string(
        'dashboard/partials/analytics.html',
        context,
        request=request
    )

    return JsonResponse({'html': html})

@login_required
@responder_required
def alerts_partial(request):
    alerts = Alert.objects.select_related(
        "accepted_by",
        "assigned_agency",
    ).all()

    agencies = Agency.objects.all()

    html = render_to_string(
        "dashboard/partials/alerts.html",
        {
            "alerts": alerts,
            "agencies": agencies,
        },
        request=request,
    )

    return JsonResponse({"html": html})


@login_required
@responder_required
def facilities_partial(request):
    facilities = Facility.objects.all()

    html = render_to_string(
        'dashboard/partials/facilities.html',
        {'facilities': facilities},
        request=request
    )

    return JsonResponse({'html': html})


@login_required
@responder_required
def users_partial(request):
    users = User.objects.all().order_by('-date_joined')

    html = render_to_string(
        'dashboard/partials/users.html',
        {'users': users},
        request=request
    )

    return JsonResponse({'html': html})

@login_required
def home_partial(request):

    alerts = Alert.objects.filter(user=request.user)

    html = render_to_string(
        "dashboard/partials/home.html",
        {
            "alerts": alerts,
        },
        request=request,
    )

    return JsonResponse({"html": html})

@login_required
def my_alerts_partial(request):

    alerts = Alert.objects.filter(
        user=request.user
    ).order_by("-created_at")

    paginator = Paginator(alerts, 3)   # 3 alerts per page

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)

    html = render_to_string(
        "dashboard/partials/my_alerts.html",
        {
            "page_obj": page_obj,
        },
        request=request,
    )

    return JsonResponse({"html": html})

@login_required
def nearby_facilities_partial(request):

    facilities = Facility.objects.all()

    html = render_to_string(
        "dashboard/partials/nearby_facilities.html",
        {
            "facilities": facilities,
        },
        request=request,
    )

    return JsonResponse({"html": html})

@login_required
def edit_profile_partial(request):

    form = CitizenProfileForm(instance=request.user)

    html = render_to_string(
        "dashboard/partials/edit_profile.html",
        {
            "form": form
        },
        request=request
    )

    return JsonResponse({
        "html": html
    })


@login_required
@responder_required
@require_POST
def accept_alert(request, alert_id):
    alert = get_object_or_404(Alert, id=alert_id)

    # Only pending alerts can be accepted
    if alert.status == 'pending':
        alert.status = 'accepted'
        alert.accepted_by = request.user
        alert.accepted_at = timezone.now()
        alert.save()
        alert.refresh_from_db()


    return JsonResponse({
        'success': True,
        'status': alert.status,
        'accepted_by': request.user.get_full_name() or request.user.username,
    })

@login_required
@responder_required
@require_POST
def resolve_alert(request, alert_id):
    alert = get_object_or_404(Alert, id=alert_id)

    # Only accepted alerts can be resolved
    if alert.status == 'accepted':
        alert.status = 'resolved'
        alert.resolved_at = timezone.now()
        alert.save()

    return JsonResponse({
        'success': True,
        'status': alert.status,
    })


@login_required
@responder_required
def assign_alert(request, alert_id):

    alert = get_object_or_404(Alert, id=alert_id)

    if request.method == "POST":

        agency = get_object_or_404(
            Agency,
            id=request.POST["agency"]
        )

        alert.assigned_agency = agency
        alert.status = "assigned"
        alert.save()

        messages.success(request, "Alert assigned successfully.")

    return redirect("dashboard")



@login_required
def alert_detail(request, pk):
    alert = get_object_or_404(
        Alert,
        pk=pk,
        user=request.user
    )

    return render(
        request,
        "dashboard/alert_detail.html",
        {
            "alert": alert
        }
    )


@login_required
def citizen_profile_partial(request):

    html = render_to_string(
        "dashboard/partials/citizen_profile.html",
        {
            "user": request.user,
        },
        request=request,
    )

    return JsonResponse({"html": html})

    
    
@login_required
def edit_profile(request):

    if request.method == "POST":

        form = CitizenProfileForm(
            request.POST,
            instance=request.user
        )
        
        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Profile updated successfully."
            )

            return redirect("home")

    else:

        form = CitizenProfileForm(
            instance=request.user
        )

    return render(
        request,
        "dashboard/edit_profile.html",
        {
            "form": form
        }
    )

@login_required
def nearby_facilities(request):

    facilities = Facility.objects.all()

    return render(
        request,
        "dashboard/nearby_facilities.html",
        {
            "facilities": facilities,
        },
    )
# @login_required
# @responder_required
# def analytics_partials(request):
#     context = {
#         "total_alerts": Alert.objects.count(),
#         "pending_alerts": Alert.objects.filter(status="pending").count(),
#         "accepted_alerts": Alert.objects.filter(status="accepted").count(),
#         "resolved_alerts": Alert.objects.filter(status="resolved").count(),
#         "total_facilities": Facility.objects.count(),
#         "total_users": User.objects.count(),
#     }
#     return render(request, "dashboard/dashboard.html", context)

# @login_required
# @responder_required
# def alerts(request):
#     alerts = Alert.objects.all().order_by("-id")

#     return render(
#         request,
#         "dashboard/alerts.html",
#         {"alerts": alerts},
#     )

# @login_required     
# @responder_required
# def facilities(request):
#     facilities = Facility.objects.all()

#     return render(
#         request,
#         "dashboard/facilities.html",
#         {
#             "facilities": facilities,
#         },
#     )
# @login_required
# @responder_required
# def users(request):
#     users = User.objects.all().order_by("-date_joined")

#     return render(
#         request,
#         "dashboard/users.html",
#         {
#             "users": users,
#         },
#     )

def landing(request):
    return render(
        request,
        "dashboard/landing.html",
    )


@login_required
def home(request):
    print('USER ROLE:', request.user.role)
    alerts = Alert.objects.filter(
        user=request.user
    ).order_by("-created_at")[:5]

    context = {
        "alerts": alerts,
        "total_alerts": alerts.count(),
    }

    return render(
        request,
        "dashboard/home.html", context,
    )

@login_required
def my_alerts(request):

 alerts = (
    Alert.objects
    .filter(user=request.user)
    .select_related("accepted_by")
    .order_by("-created_at")
)
 return render(
        request,
        "dashboard/my_alerts.html",
        {
            "alerts": alerts,
        },
    )

def sos(request):

    if request.method == 'POST':

        # ================= AUTHENTICATED USER =================
        if request.user.is_authenticated:
            full_name = (
                request.user.get_full_name()
                or request.user.username
            )

            phone = request.user.phone_number or ''

        # ================= ANONYMOUS USER =================
        else:
            full_name = request.POST.get('full_name', '').strip()
            phone = request.POST.get('phone', '').strip()


        print('POST DATA:', request.POST)

        # Create alert
        Alert.objects.create(
            user=request.user if request.user.is_authenticated else None,
            full_name=full_name,
            phone=phone,
            emergency_type=request.POST.get('emergency_type'),
            severity=request.POST.get('severity'),
            description=request.POST.get('description'),
            location=request.POST.get('location'),
            latitude=request.POST.get('latitude') or None,
            longitude=request.POST.get('longitude') or None,
        )

        messages.success(
            request,
            'Your emergency alert has been sent successfully.'
        )

        return redirect('home')

    return render(request, 'dashboard/sos.html')


class UserLoginView(LoginView):
    template_name = "auth/login.html"

    def get_success_url(self):

        if self.request.user.role == "citizen":
            return reverse_lazy("home")

        return reverse_lazy("dashboard")


class SignUpView(CreateView):
    form_class = CustomUserCreationForm
    template_name = "auth/register.html"
    success_url = reverse_lazy("login")


# def login_redirect(request):

# #     if request.user.role == "citizen":
# #         return redirect("home")

# #     return redirect("dashboard")
