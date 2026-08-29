from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.utils import timezone

class UserType(models.TextChoices):
    ADMIN = 'ADMIN', 'Administrator'
    STAFF = 'STAFF', 'Staff Member'
    COMMUNITY_LEADER = 'COMMUNITY_LEADER', 'Community Leader'
    MEMBER = 'MEMBER', 'Parish Member'
    APOSTOLATE_LEADER = 'APOSTOLATE_LEADER', 'Apostolate Leader'

class CustomUserManager(BaseUserManager):
    def create_user(self, username, email=None, password=None, user_type=UserType.STAFF, **extra_fields):
        if email:
            email = self.normalize_email(email)
        else:
            email = ''
        user = self.model(username=username, email=email, user_type=user_type, **extra_fields)
        if password:
            user.set_password(password)
        else:
            user.set_unusable_password()
        user.save(using=self._db)
        return user

    def create_superuser(self, username, email=None, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('user_type', UserType.ADMIN)
        if not email:
            email = f"{username}@admin.local"
        return self.create_user(username, email, password, **extra_fields)

class CustomUser(AbstractUser):
    user_type = models.CharField(max_length=20, choices=UserType.choices, default=UserType.STAFF)

    objects = CustomUserManager()

    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'
        ordering = ['-date_joined']

    def __str__(self):
        return f"{self.username} ({self.get_user_type_display()})"

class AdminHOD(models.Model):
    """Profile for superusers / administrators (HOD)"""
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='hod_profile')
    phone_number = models.CharField(max_length=15, blank=True)
    bio = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Administrator'
        verbose_name_plural = 'Administrators'

    def __str__(self):
        return f"Admin: {self.user.get_full_name() or self.user.username}"

class Staff(models.Model):
    """Employment details for any staff member (including those who may not have a login)"""
    POSITION_CHOICES = [
        ('CATECHIST', 'Catechist'),
        ('COOK', 'Cook'),
        ('CLEANER', 'Cleaner'),
        ('SECRETARY', 'Secretary'),
        ('TECHNICIAN', 'Technician'),
        ('SECURITY_GUARD', 'Security Guard'),
        ('ACCOUNTANT', 'Accountant'),
        ('PRIEST', 'Priest'),
    ]
    # Link to user account (nullable – a staff member may not have system access)
    user = models.OneToOneField(CustomUser, on_delete=models.SET_NULL, null=True, blank=True, related_name='staff_profile')
    middle_name = models.CharField(max_length=20, verbose_name="Middle Name")
    position = models.CharField(max_length=20, choices=POSITION_CHOICES, verbose_name="Position")
    start_date = models.DateField(default=timezone.now, verbose_name="Start Date")
    salary = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Salary (TZS)")
    phone = models.CharField(max_length=15, blank=True, verbose_name="Phone")
    contract_file = models.FileField(upload_to='contracts/', blank=True, verbose_name="Contract File")
    notes = models.TextField(blank=True, verbose_name="Notes")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Staff'
        verbose_name_plural = 'Staff'

    def __str__(self):
        return f"{self.full_name} - {self.get_position_display()}"