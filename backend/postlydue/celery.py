"""
Celery config for postlydue project.
"""

import os

from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'postlydue.settings')

app = Celery('postlydue')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()
