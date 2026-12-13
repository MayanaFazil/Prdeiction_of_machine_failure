"""
WSGI config for project1 project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/4.0/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project1.settings')

application = get_wsgi_application()

if os.environ.get('VERCEL'):
    # The database on Vercel starts empty, so create the tables at startup.
    from django.core.management import call_command
    call_command('migrate', interactive=False, verbosity=0)

# Vercel's Python runtime looks for a variable named `app`.
app = application
