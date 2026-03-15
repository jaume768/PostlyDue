"""
WSGI config for postlydue project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'postlydue.settings')

application = get_wsgi_application()
