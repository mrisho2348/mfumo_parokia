from django.db import models

class AssetCategory(models.Model):
    """Category like Church, Sacristy, Office, Grotto, etc."""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Asset Category"
        verbose_name_plural = "Asset Categories"

class AssetItem(models.Model):
    CONDITION_CHOICES = [
        ('IN_USE', 'In Use'),
        ('NOT_IN_USE', 'Not in Use'),
        ('BROKEN', 'Broken'),
        ('NEEDS_REPAIR', 'Needs Repair'),
    ]
    name = models.CharField(max_length=200, verbose_name="Item Name")
    category = models.ForeignKey(AssetCategory, on_delete=models.CASCADE, verbose_name="Category")
    quantity = models.IntegerField(default=1, verbose_name="Quantity")
    condition = models.CharField(max_length=20, choices=CONDITION_CHOICES, default='IN_USE', verbose_name="Condition")
    location = models.CharField(max_length=200, blank=True, verbose_name="Location (room, hall, etc.)")
    remarks = models.TextField(blank=True, verbose_name="Additional Remarks")
    entry_date = models.DateField(auto_now_add=True, verbose_name="Entry Date")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} - {self.quantity} - {self.get_condition_display()}"

    class Meta:
        verbose_name = "Asset Item"
        verbose_name_plural = "Asset Items"