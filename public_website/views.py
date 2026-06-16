from django.shortcuts import redirect
from django.conf import settings
from django.shortcuts import render
from django.utils.translation import gettext as _
from matukio.models import Event  # adjust import to your Event model


def set_language(request):
    if request.method == 'POST':
        lang = request.POST.get('language', 'sw')
    else:
        lang = request.GET.get('lang', 'sw')
    
    if lang in ['sw', 'en']:
        request.session['language'] = lang
    return redirect(request.META.get('HTTP_REFERER', '/'))

def home(request):
    context = {
        'title': _('Home'),
        'upcoming_events': Event.objects.all().order_by('date')[:5],  # Show next 5 upcoming events
    }
    return render(request, 'public/home.html', context)

def about(request):
    context = {
        'total_zones': 12,          # optional: pass dynamic stats from your models
        'total_communities': 48,
        'total_households': 1200,
        'total_members': 5000,
    }
    return render(request, 'public/about.html', context)

def events(request):
    events_list = Event.objects.all().order_by('-date')
    return render(request, 'public/events.html', {'events': events_list, 'title': _('Events')})

def contact(request):
    return render(request, 'public/contact.html', {'title': _('Contact')})