"""
WSGI config for Vercel.

It exposes the WSGI callable as a module-level variable named ``app``,
as required by the Vercel Python runtime.
"""
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "qazfinance_platform.settings")
app = get_wsgi_application()
