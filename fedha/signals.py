# fedha/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import CashbookEntry

@receiver(post_save, sender=CashbookEntry)
def check_budget_threshold(sender, instance, created, **kwargs):
    """
    Signal hii inaangalia kama matumizi yamezidi kiasi kilichopangwa kwenye bajeti
    na kuweka ONYO (Warning Alert) bila kukwamisha muamala kusave.
    """
    if created: # Inafanya kazi tu pale muamala mpya unapoingizwa
        category = instance.category
        budget_head = category.default_budget_head

        # Tunafanya ukaguzi kwa matumizi (EXPENSE) tu yenye Bajeti
        if category.category_type == 'EXPENSE' and budget_head:
            planned = budget_head.planned_amount
            actual = budget_head.actual_amount # Hii inaita ile @property yetu live
            percentage = budget_head.percentage_implementation()

            # Kama matumizi yamevuka 100% ya bajeti iliyopangwa
            if actual > planned:
                over_amount = actual - planned
                warning_message = (
                    f"[ALERTI YA BAJETI] Matumizi kwenye fungu la '{budget_head.name}' "
                    f"yamezidi bajeti iliyopangwa kwa TZS {over_amount:,.2f} ({percentage:.1f}%). "
                    f"Muamala huu wa TZS {instance.amount:,.2f} umeruhusiwa kwa dharura."
                )
                
                # Tunatumia .update() ili kuzuia signal isijirudie (Infinite Loop)
                CashbookEntry.objects.filter(pk=instance.pk).update(system_notes=warning_message)
                
                # HAPA UNAWEZA KUWEKA CODE ZA KUTUMA EMAIL AU SMS KWA PAROKO/KAMATI YA FEDHA
                # mfano: send_mail('Onyo la Bajeti', warning_message, 'system@parokia.or.tz', [paroko_email])
