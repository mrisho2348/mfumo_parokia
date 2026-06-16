from django.utils.translation import activate
from django.conf import settings

class SimpleLanguageMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        lang = request.session.get('language', settings.LANGUAGE_CODE)
        if lang not in ['sw', 'en']:
            lang = 'sw'
        activate(lang)                # activates Django’s i18n
        request.LANGUAGE_CODE = lang  # makes it available in templates
        response = self.get_response(request)
        return response