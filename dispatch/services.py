from dispatch.models import DispatchRule


class DispatchService:

    @staticmethod
    def dispatch(alert):

        try:
            rule = DispatchRule.objects.select_related(
                "primary_agency",
                "secondary_agency",
            ).get(
                emergency_type=alert.emergency_type,
                auto_assign=True,
            )

        except DispatchRule.DoesNotExist:
            return False

        alert.assigned_agency = rule.primary_agency
        alert.status = "assigned"
        alert.save()

        return True