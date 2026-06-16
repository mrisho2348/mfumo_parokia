from django.contrib import admin
from .models import Sacrament

@admin.register(Sacrament)
class SacramentAdmin(admin.ModelAdmin):
    list_display = ('member', 'sacrament_type', 'date', 'minister', 'certificate_number')
    list_filter = ('sacrament_type', 'date')
    search_fields = ('member__christian_name',)