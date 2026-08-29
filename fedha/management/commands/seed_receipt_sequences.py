from django.core.management.base import BaseCommand
from django.db.models import Max

from fedha.models import Contribution, ReceiptSequence


class Command(BaseCommand):
    help = (
        "Jaza (seed) ReceiptSequence kutoka kwenye Contribution zilizopo tayari, "
        "ili kihesabu kipya cha namba za risiti kisianze kutoka sifuri na "
        "kugongana na risiti za zamani. Salama kuendesha mara nyingi (idempotent) - "
        "haiharibu chochote ikiwa hakuna Contribution."
    )

    def handle(self, *args, **options):
        total_contributions = Contribution.objects.count()
        self.stdout.write(f"Jumla ya Contribution kwenye database: {total_contributions}")

        if total_contributions == 0:
            self.stdout.write(self.style.WARNING(
                "Hakuna Contribution yoyote kwenye database bado - hakuna cha kujaza. "
                "Hii ni kawaida kama mfumo ni mpya; ReceiptSequence itajazwa "
                "yenyewe kadri michango inavyoongezwa."
            ))
            return

        contribution_types = Contribution.objects.values_list(
            'contribution_type', flat=True
        ).distinct()

        seeded_count = 0
        for ctype in contribution_types:
            years = Contribution.objects.filter(
                contribution_type=ctype
            ).dates('date', 'year')

            for d in years:
                year = d.year
                last_receipt = Contribution.objects.filter(
                    contribution_type=ctype, date__year=year
                ).aggregate(m=Max('receipt_number'))['m']

                if not last_receipt:
                    continue

                try:
                    last_num = int(last_receipt.split('-')[-1])
                except (ValueError, IndexError):
                    self.stdout.write(self.style.WARNING(
                        f"  {ctype}-{year}: receipt_number '{last_receipt}' "
                        f"haifuati muundo unaotarajiwa - imerukwa (skipped)."
                    ))
                    continue

                seq, created = ReceiptSequence.objects.update_or_create(
                    contribution_type=ctype,
                    year=year,
                    defaults={'last_number': last_num},
                )
                seeded_count += 1
                action = "created" if created else "updated"
                self.stdout.write(f"  {ctype}-{year}: seeded to {last_num} ({action})")

        self.stdout.write(self.style.SUCCESS(
            f"\nImekamilika: mistari {seeded_count} ya ReceiptSequence "
            f"imejazwa/imesasishwa kutoka {total_contributions} Contribution."
        ))