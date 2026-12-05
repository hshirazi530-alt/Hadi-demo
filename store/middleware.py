from django.http import HttpResponsePermanentRedirect
from .models import SeoRedirect


class SeoRedirectMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        rule = SeoRedirect.objects.filter(old_path=request.path, is_active=True).first()
        if rule:
            return HttpResponsePermanentRedirect(rule.new_path)
        return self.get_response(request)
