from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Runs the always-live demo match"

    def handle(self, *args, **options):
        # TODO (you write this): loop forever, make one ball,
        # then wait less than 3 seconds.
        self.stdout.write("Simulator is not written yet.")
