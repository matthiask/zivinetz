from django.core.management.base import BaseCommand

from zivinetz.models import ExpenseReport


class Command(BaseCommand):
    help = "Store the current compensation rates of paid expense reports."

    def handle(self, *args, **options):
        reports = ExpenseReport.objects.filter(
            status__gte=ExpenseReport.PAID, compensation_snapshot__isnull=True
        ).select_related("assignment", "specification")
        count = 0
        for report in reports:
            report.save()
            count += 1
        self.stdout.write(f"Froze {count} paid expense reports.")
