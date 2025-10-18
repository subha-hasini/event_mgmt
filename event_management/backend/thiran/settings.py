INSTALLED_APPS = [
# ...
'rest_framework',
'events',
]


# email for demo
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'


# Celery (example)
CELERY_BROKER_URL = 'redis://redis:6379/0'