from django.apps import AppConfig


class DeviceManagerConfig(AppConfig):
    def ready(self):
        # Register custom admin URLs after app registry is ready
        from django.contrib import admin
        from . import urls_admin
        original_get_urls = admin.site.get_urls
        def get_urls_with_custom(self):
            return urls_admin.urlpatterns + original_get_urls()
        admin.site.get_urls = get_urls_with_custom.__get__(admin.site, type(admin.site))
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'device_manager'
