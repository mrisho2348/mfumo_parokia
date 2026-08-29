from django.db import models
from django.db.models import Q, Sum
from django.utils import timezone
from wanajumuiya.models import Member  # Inategemea app yako ya wanajumuiya
from django.db.models import Max
from django.db import models, transaction, IntegrityError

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
    """Budget line item like Salaries, Repairs, Tithes, etc."""
    name = models.CharField(max_length=200, unique=True)
    financial_year = models.ForeignKey(FinancialYear, on_delete=models.CASCADE, related_name='budget_heads')
    planned_amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Planned Amount (TZS)")
    remarks = models.TextField(blank=True, verbose_name="Additional Remarks")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def actual_amount(self):
        """
        Inapiga hesabu ya mapato/matumizi ya jumla pamoja na michango ya waumini 
        inayoangukia chini ya BudgetHead hii kwa mwaka husika wa fedha.
        """
        # 1. Kupata jumla kutoka kwenye CashbookEntry (Sadaka za kapu, umeme, nk)
        cashbook_total = CashbookEntry.objects.filter(
            category__default_budget_head=self,
            date__range=(self.financial_year.start_date, self.financial_year.end_date)
        ).aggregate(Sum('amount'))['amount__sum'] or 0

        # 2. Kupata jumla kutoka kwenye Contribution za wanajumuiya (Zaka, Mavuno, nk)
        # Hapa inatafuta kama jina la BudgetHead linafanana au limeunganishwa na aina ya mchango
        contribution_total = Contribution.objects.filter(
            budget_head=self,
            date__range=(self.financial_year.start_date, self.financial_year.end_date)
        ).aggregate(Sum('amount'))['amount__sum'] or 0

        return cashbook_total + contribution_total

    def balance(self):
        return self.planned_amount - self.actual_amount

    def percentage_implementation(self):
        if self.planned_amount == 0:
            return 0
        return (self.actual_amount / self.planned_amount) * 100

    def __str__(self):
        return f"{self.name} ({self.financial_year.name})"


class ReceiptSequence(models.Model):
    """
    Kihesabu salama cha namba za risiti - mstari mmoja kwa kila
    (aina ya mchango, mwaka). last_number inaongezwa ndani ya
    select_for_update() ili kuzuia mbio-mbio (race condition) kati
    ya maombi ya wakati mmoja.
    """
    contribution_type = models.CharField(max_length=20)
    year = models.PositiveIntegerField()
    last_number = models.PositiveIntegerField(default=0)
 
    class Meta:
        unique_together = ('contribution_type', 'year')
        verbose_name = "Receipt Sequence"
        verbose_name_plural = "Receipt Sequences"
 
    def __str__(self):
        return f"{self.contribution_type}-{self.year}: {self.last_number}"
 
 
class Contribution(models.Model):
    """Individual member contributions mapped directly to a BudgetHead"""
    CONTRIBUTION_TYPES = [
        ('ZAKA', 'Tithe'),
        ('SADAKA', 'Offering'),
        ('MAVUNO', 'Harvest Offering'),
        ('SADAKA_10', '10% Offering'),
        ('ZAKA_SPECIAL', 'Special Tithe'),
        ('ADA_YA_UBATIZO', 'Ada ya Ubatizo (Baptism Levy)'),
    ]
    member = models.ForeignKey('wanajumuiya.Member', on_delete=models.CASCADE, verbose_name="Member")
    contribution_type = models.CharField(max_length=20, choices=CONTRIBUTION_TYPES, verbose_name="Contribution Type")
    budget_head = models.ForeignKey(
        'BudgetHead', null=True, blank=True, on_delete=models.SET_NULL,
        related_name='contributions', verbose_name="Fungu la Bajeti"
    )
    amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Amount (TZS)")
    date = models.DateField(default=timezone.now, verbose_name="Date")
    receipt_number = models.CharField(max_length=50, unique=True, blank=True, verbose_name="Receipt Number")
    remarks = models.TextField(blank=True)
    collection_batch = models.ForeignKey(
        'CollectionBatch', null=True, blank=True, on_delete=models.SET_NULL,
        related_name='contributions', verbose_name="Kifurushi cha Makusanyo"
    )
 
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
 
    def _generate_receipt_number(self):
        """
        Inatoa namba ya risiti INAYOFUATA kwa usalama, kwa kufunga
        (lock) mstari wa ReceiptSequence wa (aina, mwaka) huu wakati
        wa ku-ongeza - maombi mengine ya wakati mmoja yatasubiri
        foleni badala ya kusoma namba ile ile.
        """
        prefix = self.contribution_type[:4].upper()
        year = self.date.year
 
        with transaction.atomic():
            seq, _ = ReceiptSequence.objects.select_for_update().get_or_create(
                contribution_type=self.contribution_type,
                year=year,
                defaults={'last_number': 0},
            )
            seq.last_number += 1
            seq.save(update_fields=['last_number'])
            new_num = seq.last_number
 
        return f"{prefix}-{year}-{new_num:04d}"
 
    def save(self, *args, **kwargs):
        if self.receipt_number:
            # Risiti tayari ipo (mfano: update ya rekodi iliyopo) - hifadhi kawaida.
            super().save(*args, **kwargs)
            return
 
        # Jaribu mara chache endapo IntegrityError itatokea kwa sababu nyingine
        # (mfano: data ya zamani yenye mgongano na sequence mpya) - kinga ya
        # ziada juu ya lock ya select_for_update hapo juu.
        max_attempts = 3
        last_error = None
        for attempt in range(max_attempts):
            self.receipt_number = self._generate_receipt_number()
            try:
                with transaction.atomic():
                    super().save(*args, **kwargs)
                return
            except IntegrityError as exc:
                last_error = exc
                self.receipt_number = ''  # rudisha wazi, jaribu namba nyingine
        raise last_error
 
    def __str__(self):
        member_name = getattr(self.member, 'christian_name', str(self.member))
        return f"{member_name} - {self.get_contribution_type_display()} - {self.amount} TZS"
 
    class Meta:
        ordering = ['-date']


class CollectionBatch(models.Model):
    """Makusanyo yaliyowekwa na kiongozi na kusubiri uthibitisho wa mhasibu."""
    STATUS_CHOICES = [
        ('DRAFT', 'Rasimu'),
        ('SUBMITTED', 'Yamewasilishwa'),
        ('APPROVED', 'Yameidhinishwa'),
        ('REJECTED', 'Yamekataliwa'),
    ]
    community = models.ForeignKey('wanajumuiya.Community', on_delete=models.CASCADE, related_name='collection_batches')
    created_by = models.ForeignKey('wafanyakazi.CustomUser', on_delete=models.PROTECT, related_name='created_collection_batches')
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default='DRAFT')
    submitted_at = models.DateTimeField(null=True, blank=True)
    approved_at = models.DateTimeField(null=True, blank=True)
    approved_by = models.ForeignKey('wafanyakazi.CustomUser', null=True, blank=True, on_delete=models.SET_NULL, related_name='approved_collection_batches')
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def total_amount(self):
        return self.contributions.aggregate(total=Sum('amount'))['total'] or 0

    def __str__(self):
        return f"{self.community.name} - {self.created_at:%Y-%m-%d}"

    class Meta:
        ordering = ['-created_at']


class HouseholdPledge(models.Model):
    """Ahadi ya kaya kwa Mavuno au mradi wa maendeleo."""
    PLEDGE_TYPES = [('MAVUNO', 'Mavuno'), ('MAENDELEO', 'Maendeleo')]
    household = models.ForeignKey('wanajumuiya.Household', on_delete=models.CASCADE, related_name='pledges')
    financial_year = models.ForeignKey(FinancialYear, on_delete=models.PROTECT, related_name='household_pledges')
    pledge_type = models.CharField(max_length=12, choices=PLEDGE_TYPES, default='MAVUNO')
    pledged_amount = models.DecimalField(max_digits=12, decimal_places=2)
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey('wafanyakazi.CustomUser', null=True, on_delete=models.SET_NULL, related_name='created_pledges')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def paid_amount(self):
        return Contribution.objects.filter(
            member__household=self.household,
            contribution_type='MAVUNO',
            date__range=(self.financial_year.start_date, self.financial_year.end_date),
        ).filter(
            Q(collection_batch__isnull=True) | Q(collection_batch__status='APPROVED')
        ).aggregate(total=Sum('amount'))['total'] or 0

    @property
    def balance(self):
        return max(self.pledged_amount - self.paid_amount, 0)

    class Meta:
        unique_together = ('household', 'financial_year', 'pledge_type')
        ordering = ['household__head_of_household']


class CashCategory(models.Model):
    CATEGORY_TYPE = [('INCOME', 'Mapato'), ('EXPENSE', 'Matumizi')]

    name = models.CharField(max_length=100, unique=True)       
    category_type = models.CharField(max_length=10, choices=CATEGORY_TYPE)
    default_budget_head = models.ForeignKey(
        BudgetHead, null=True, blank=True, on_delete=models.SET_NULL, related_name='categories'
    )
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} ({self.get_category_type_display()})"


class CashbookEntry(models.Model):
    category = models.ForeignKey(CashCategory, on_delete=models.PROTECT, related_name='entries')
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    date = models.DateField(verbose_name="Tarehe ya Muamala")
    description = models.TextField(blank=True, verbose_name="Maelezo/Mchanganuo")
    system_notes = models.TextField(blank=True, null=True, verbose_name="Mawasiliano ya Mfumo") # Imeongezwa kwa ajili ya Alerts
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.category.name} - {self.amount} TZS ({self.date})"


class BaptismLevyRate(models.Model):
    """
    Kiwango cha ada ya ubatizo kwa kila Jumuiya, kwa mwaka wa fedha husika.
    Jumla inayopaswa kulipwa HAIHIFADHIWI hapa - inahesabiwa moja kwa moja
    (idadi ya waliobatizwa sasa x kiwango hiki) kila ripoti inapofunguliwa,
    ili isasike kiotomatiki mtu anapobatizwa mpya.
    """
    financial_year = models.ForeignKey(
        'FinancialYear', on_delete=models.CASCADE, related_name='baptism_levy_rates'
    )
    community = models.ForeignKey(
        'wanajumuiya.Community', on_delete=models.CASCADE, related_name='baptism_levy_rates'
    )
    amount_per_member = models.DecimalField(
        max_digits=10, decimal_places=2, verbose_name="Kiasi kwa Kila Aliyebatizwa (TZS)"
    )
 
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
 
    def __str__(self):
        return f"{self.community.name} - {self.financial_year.name}: TZS {self.amount_per_member}"
 
    class Meta:
        verbose_name = "Baptism Levy Rate"
        verbose_name_plural = "Baptism Levy Rates"
        unique_together = ('financial_year', 'community')
