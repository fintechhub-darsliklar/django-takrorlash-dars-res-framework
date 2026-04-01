# core/management/commands/hello.py
from django.core.management.base import BaseCommand
from django.utils import timezone

class Command(BaseCommand):
    help = 'Prints a simple greeting and the current time.'

    def handle(self, *args, **options):
        """
        The actual logic of the command.
        """
        time = timezone.now().strftime('%H:%M:%S on %Y-%m-%d')
        self.stdout.write(self.style.ERROR(f'Hello! The current time is: {time}'))

