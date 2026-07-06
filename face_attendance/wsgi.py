
"""
WSGI config for face_attendance project.

It exposes the WSGI callable as the module-level variable named "application".
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "face_attendance.settings"
)

application = get_wsgi_application()