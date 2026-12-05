"""Keep demo fixtures out of hosted and non-SQLite databases."""

from django.conf import settings
from django.core.management.base import CommandError
from django.db import connection


def require_local_demo_database():
    if not settings.DEBUG or connection.vendor != "sqlite":
        raise CommandError("Demo seeding requires DEBUG=True and a local SQLite database.")
