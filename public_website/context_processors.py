def language_strings(request):
    lang = request.LANGUAGE_CODE if hasattr(request, 'LANGUAGE_CODE') else 'sw'
    strings = {
        'sw': {
            'welcome': 'Karibu Parokia ya Epifania',
            'about_us': 'Kuhusu Sisi',
            'events': 'Matukio',
            # ... add more as needed
        },
        'en': {
            'welcome': 'Welcome to Epifania Parish',
            'about_us': 'About Us',
            'events': 'Events',
            # ...
        }
    }
    return {'lang_strings': strings.get(lang, strings['sw'])}