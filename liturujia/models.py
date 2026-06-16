from django.db import models
from wanajumuiya.models import Member

class Sacrament(models.Model):
    SACRAMENT_TYPES = [
        ('BAPTISM', 'Baptism'),
        ('FIRST_COMMUNION', 'First Communion'),
        ('CONFIRMATION', 'Confirmation'),
        ('MARRIAGE', 'Marriage'),
    ]
    member = models.ForeignKey(Member, on_delete=models.CASCADE, verbose_name="Member")
    sacrament_type = models.CharField(max_length=20, choices=SACRAMENT_TYPES, verbose_name="Sacrament Type")
    date = models.DateField(verbose_name="Date Received")
    minister = models.CharField(max_length=200, verbose_name="Minister (Priest/Bishop)")
    certificate_number = models.CharField(max_length=50, blank=True, verbose_name="Certificate Number")
    remarks = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.member.christian_name} - {self.get_sacrament_type_display()} - {self.date}"

    class Meta:
        verbose_name = "Sacrament"
        verbose_name_plural = "Sacraments"