from django.contrib import admin
from .models import Zone, Community, Household, Member

@admin.register(Zone)
class ZoneAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

@admin.register(Community)
class CommunityAdmin(admin.ModelAdmin):
    list_display = ('name', 'zone')
    list_filter = ('zone',)
    search_fields = ('name',)

@admin.register(Household)
class HouseholdAdmin(admin.ModelAdmin):
    list_display = ('head_of_household', 'community', 'number_of_family_members', 'registration_date')
    list_filter = ('community',)
    search_fields = ('head_of_household',)

@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ('christian_name', 'gender', 'household', 'is_baptized', 'has_first_communion')
    list_filter = ('gender', 'is_baptized', 'household__community__zone')
    search_fields = ('christian_name',)