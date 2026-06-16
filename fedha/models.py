from django.db import models
from wanajumuiya.models import Member   # Assuming you have a Member model in wanajumuiya
from django.utils import timezone

class FinancialYear(models.Model):
    """Financial year e.g., 2025/2026"""
    name = models.CharField(max_length=9, unique=True, help_text="e.g., 2025/2026")
    is_active = models.BooleanField(default=True)
    start_date = models.DateField()
    end_date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.name

class BudgetHead(models.Model):
    """Budget line item like Salaries, Repairs, etc."""
    name = models.CharField(max_length=200, unique=True)
    financial_year = models.ForeignKey(FinancialYear, on_delete=models.CASCADE)
    planned_amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Planned Amount (TZS)")
    actual_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0, verbose_name="Actual Amount (TZS)")
    remarks = models.TextField(blank=True, verbose_name="Additional Remarks")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def balance(self):
        return self.planned_amount - self.actual_amount

    def percentage_implementation(self):
        if self.planned_amount == 0:
            return 0
        return (self.actual_amount / self.planned_amount) * 100

    def __str__(self):
        return f"{self.name} ({self.financial_year.name})"

class Contribution(models.Model):
    CONTRIBUTION_TYPES = [
        ('ZAKA', 'Tithe'),
        ('SADAKA', 'Offering'),
        ('MAVUNO', 'Harvest Offering'),
        ('SADAKA_10', '10% Offering'),
        ('ZAKA_SPECIAL', 'Special Tithe'),
    ]
    member = models.ForeignKey(Member, on_delete=models.CASCADE, verbose_name="Member")
    contribution_type = models.CharField(max_length=20, choices=CONTRIBUTION_TYPES, verbose_name="Contribution Type")
    amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Amount (TZS)")
    date = models.DateField(default=timezone.now, verbose_name="Date")
    receipt_number = models.CharField(max_length=50, unique=True, blank=True, verbose_name="Receipt Number")
    remarks = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.receipt_number:
            # Auto generate receipt number: ZAKA-2026-0001 style
            prefix = self.contribution_type[:4].upper()
            last = Contribution.objects.filter(contribution_type=self.contribution_type).count() + 1
            self.receipt_number = f"{prefix}-{self.date.year}-{last:04d}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.member.christian_name} - {self.get_contribution_type_display()} - {self.amount} TZS"

    class Meta:
        ordering = ['-date']