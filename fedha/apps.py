# fedha/apps.py
from django.apps import AppConfig

class FedhaConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'fedha'

    def ready(self):
        import fedha.signals # Inasajili signal hapa
