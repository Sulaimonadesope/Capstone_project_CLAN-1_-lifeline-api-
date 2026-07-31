# services/dispatch.py

from agencies.models import DispatchRule


def auto_assign_agency(alert):

    try:
        rule = DispatchRule.objects.select_related(
            "primary_agency"
        ).get(
            emergency_type=alert.emergency_type,
            auto_assign=True,
        )

    except DispatchRule.DoesNotExist:
        return None

    alert.assigned_agency = rule.primary_agency
    alert.status = "assigned"
    alert.save(
        update_fields=["assigned_agency", "status"]
    )

    return rule.primary_agency