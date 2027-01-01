from django.apps import AppConfig


class AllauthCloudflareKumoConfig(AppConfig):
    name = "allauth_cloudflare_kumo"
    verbose_name = "allauth in Kumo"

    def ready(self) -> None:
        from . import checks  # noqa: F401
