from django.core.management.base import BaseCommand

from website.callback_retention import (
    expired_callback_requests,
    purge_expired_callback_requests,
)


class Command(BaseCommand):
    help = "Remove expired callback requests."

    def add_arguments(self, parser):
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="Count expired records without deleting them.",
        )

    def handle(self, *args, **options):
        if options["dry_run"]:
            count = expired_callback_requests().count()
            self.stdout.write(
                f"DRY RUN: {count} expired callback requests."
            )
            return

        count = purge_expired_callback_requests()

        self.stdout.write(
            self.style.SUCCESS(
                f"Deleted {count} expired callback requests."
            )
        )
