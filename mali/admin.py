from django.contrib import admin
from .models import AssetCategory, AssetItem

@admin.register(AssetCategory)
class AssetCategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(AssetItem)
class AssetItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'quantity', 'condition', 'location')
    list_filter = ('category', 'condition')
    search_fields = ('name',)