from django.contrib import admin
from django.urls import path, include
from django.contrib.auth.views import LogoutView
from accounts.views import CustomLoginView

urlpatterns = [
      # Public website (root)
    path('', include('public_website.urls')), 
    path('admin/', admin.site.urls),
    path('login/', CustomLoginView.as_view(), name='login'),  
    path('logout/', LogoutView.as_view(), name='logout'),
    
    # Include app URLs
    path('accounts/', include('accounts.urls')),
    path('staff/', include('wafanyakazi.urls', namespace='wafanyakazi')),
    path('community/', include('wanajumuiya.urls', namespace='wanajumuiya')),
    path('finances/', include('mali.urls', namespace='mali')),
    path('donations/', include('fedha.urls', namespace='fedha')),
    path('liturgy/', include('liturujia.urls', namespace='liturujia')),
    path('events/', include('matukio.urls', namespace='matukio')),
    path('reports/', include('ripoti.urls', namespace='ripoti')),
]