from django.db import models
from django.utils import timezone

class Zone(models.Model):
    """Zone (Kanda) – e.g., Immaculate Zone"""
    name = models.CharField(max_length=100, unique=True, verbose_name="Zone Name")
    description = models.TextField(blank=True, verbose_name="Description")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Zone"
        verbose_name_plural = "Zones"

class Community(models.Model):
    """Small community (Jumuiya) within a zone"""
    name = models.CharField(max_length=100, verbose_name="Community Name")
    zone = models.ForeignKey(Zone, on_delete=models.SET_NULL, null=True, verbose_name="Zone")
    leader = models.ForeignKey(
        'wafanyakazi.CustomUser',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='led_communities',
        verbose_name="Community Leader",
    )
    description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} - {self.zone.name if self.zone else 'No Zone'}"

    class Meta:
        verbose_name = "Community"
        verbose_name_plural = "Communities"

class Household(models.Model):
    """Household/Family (Kaya)"""
    head_of_household = models.CharField(max_length=200, verbose_name="Head of Household")
    address = models.TextField(blank=True, verbose_name="Address")
    community = models.ForeignKey(Community, on_delete=models.SET_NULL, null=True, verbose_name="Community")
    number_of_family_members = models.IntegerField(default=0, verbose_name="Number of Family Members")
    remarks = models.TextField(blank=True, verbose_name="Additional Remarks")
    registration_date = models.DateField(default=timezone.now, verbose_name="Registration Date")
    phone = models.CharField(max_length=15, blank=True, verbose_name="Phone Number")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.head_of_household} - {self.community.name if self.community else 'No Community'}"

    class Meta:
        verbose_name = "Household"
        verbose_name_plural = "Households"

class Member(models.Model):
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
    ]
    ROLE_IN_HOUSEHOLD_CHOICES = [
        ('HEAD', 'Head of Household'),
        ('SPOUSE', 'Spouse'),
        ('CHILD', 'Child'),
        ('OTHER', 'Other Relative'),
    ]
    # Personal details
    user = models.OneToOneField(
        'wafanyakazi.CustomUser',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='member_profile',
        verbose_name="Login Account",
    )
    christian_name = models.CharField(max_length=200, verbose_name="Christian Name")
    family_name = models.CharField(max_length=200, blank=True, verbose_name="Family Name")
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, verbose_name="Gender")
    date_of_birth = models.DateField(null=True, blank=True, verbose_name="Date of Birth")
    phone = models.CharField(max_length=15, blank=True, verbose_name="Phone Number")

    # Family
    household = models.ForeignKey(Household, on_delete=models.CASCADE, verbose_name="Household")
    role_in_household = models.CharField(max_length=10, choices=ROLE_IN_HOUSEHOLD_CHOICES, default='CHILD', verbose_name="Role in Household")

    # Sacraments (simple flags – detailed records in liturgy app)
    is_baptized = models.BooleanField(default=False, verbose_name="Is Baptized")
    has_first_communion = models.BooleanField(default=False, verbose_name="Has First Communion")
    is_confirmed = models.BooleanField(default=False, verbose_name="Is Confirmed")
    is_married = models.BooleanField(default=False, verbose_name="Is Married")

    # Additional
    is_apostolate_member = models.BooleanField(default=False, verbose_name="Is Member of Apostolate Group?")
    notes = models.TextField(blank=True, verbose_name="Notes")

    card_number = models.CharField(max_length=20, blank=True, verbose_name="Namba ya Kadi")
    age = models.PositiveIntegerField(null=True, blank=True,verbose_name="Umri (tumia hii kama tarehe ya kuzaliwa haijulikani)")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.christian_name

    class Meta:
        verbose_name = "Member"
        verbose_name_plural = "Members"

    def save(self, *args, **kwargs):
        # Recalculate age if date_of_birth is set
        if self.date_of_birth and not self.age:
            today = timezone.now().date()
            self.age = today.year - self.date_of_birth.year - ((today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day))
        # Recalculate date_of_birth if age is set and date_of_birth is not
        if self.age and not self.date_of_birth:
            current_year = timezone.now().year
            birth_year = current_year - self.age
            self.date_of_birth = timezone.datetime(birth_year, 1, 1).date()
        super().save(*args, **kwargs)   


class Attendance(models.Model):
    """Mahudhurio ya Muumini - kwenye ibada za Jumuiya au Kanisani"""
 
    RECORD_TYPE_CHOICES = [
        ('COMMUNITY', 'Ibada ya Jumuiya'),
        ('CHURCH', 'Misa Kanisani'),
    ]
 
    member = models.ForeignKey(
        'wanajumuiya.Member', on_delete=models.CASCADE,
        related_name='attendance_records', verbose_name="Muumini"
    )
    record_type = models.CharField(
        max_length=10, choices=RECORD_TYPE_CHOICES, verbose_name="Aina ya Mahudhurio"
    )
    date = models.DateField(default=timezone.now, verbose_name="Tarehe")
    present = models.BooleanField(default=True, verbose_name="Alihudhuria?")
    remarks = models.TextField(blank=True, verbose_name="Maelezo")
 
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
 
    def __str__(self):
        status = "Alihudhuria" if self.present else "Hakuhudhuria"
        return f"{self.member.christian_name} - {self.get_record_type_display()} - {self.date} ({status})"
 
    class Meta:
        verbose_name = "Attendance Record"
        verbose_name_plural = "Attendance Records"
        ordering = ['-date']        