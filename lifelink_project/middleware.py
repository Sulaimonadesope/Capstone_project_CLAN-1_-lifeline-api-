from django.contrib.auth.decorators import login_required


class DisableCacheMiddleware:
    """
    Prevent browsers from caching authenticated pages.
    This stops the browser Back button from showing
    stale login/dashboard pages.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        response = self.get_response(request)

        if request.user.is_authenticated:
            response["Cache-Control"] = (
                "no-store, no-cache, must-revalidate, "
                "max-age=0, private"
            )
            response["Pragma"] = "no-cache"
            response["Expires"] = "0"

        return response