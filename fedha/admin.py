from django.contrib import admin
from import_export import resources
from import_export.admin import ImportExportModelAdmin
from .models import FinancialYear, BudgetHead, Contribution, CollectionBatch, HouseholdPledge

class ContributionResource(resources.ModelResource):
    class Meta:
        model = Contribution

@admin.register(FinancialYear)
class FinancialYearAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_active', 'start_date', 'end_date')
    list_filter = ('is_active',)

@admin.register(BudgetHead)
class BudgetHeadAdmin(admin.ModelAdmin):
    list_display = ('name', 'financial_year', 'planned_amount', 'actual_amount', 'percentage_implementation')
    list_filter = ('financial_year',)
    search_fields = ('name',)

@admin.register(Contribution)
class ContributionAdmin(ImportExportModelAdmin):
    resource_class = ContributionResource
    list_display = ('member', 'contribution_type', 'amount', 'date', 'receipt_number')
    list_filter = ('contribution_type', 'date')
    search_fields = ('member__christian_name', 'receipt_number')
    date_hierarchy = 'date'

admin.site.register(CollectionBatch)
admin.site.register(HouseholdPledge)
