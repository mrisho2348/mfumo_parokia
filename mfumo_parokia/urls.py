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
    path('community-leader/', include('accounts.community_leader_urls')),
    path('member/', include('accounts.member_urls')),
    path('apostolate-leader/', include('accounts.apostolate_leader_urls')),
    path('secretary/', include('accounts.secretary_urls')),
    path('accountant/', include('accounts.accountant_urls')),
    path('priest/', include('accounts.priest_urls')),
    path('catechist/', include('accounts.catechist_urls')),
    path('staff-portal/', include('accounts.staff_urls')),
    path('staff/', include('wafanyakazi.urls', namespace='wafanyakazi')),
    path('community/', include('wanajumuiya.urls', namespace='wanajumuiya')),
    path('finances/', include('mali.urls', namespace='mali')),
    path('donations/', include('fedha.urls', namespace='fedha')),
    path('liturgy/', include('liturujia.urls', namespace='liturujia')),
    path('events/', include('matukio.urls', namespace='matukio')),
    path('reports/', include('ripoti.urls', namespace='ripoti')),
]