from django.core.management.base import BaseCommand
from device_manager.models import RaspberryPi
from device_manager.services import ConfigurationDeploymentService

class Command(BaseCommand):
    help = 'Check SSH status for all Raspberry Pis and update their status field.'

    def handle(self, *args, **options):
        service = ConfigurationDeploymentService()
        for pi in RaspberryPi.objects.all():
            ssh_ok, _ = service.test_pi_connection(pi)
            pi.ssh_status = ssh_ok
            pi.save(update_fields=['ssh_status'])
            self.stdout.write(f"{pi.pi_name} ({pi.pi_ip}): {'OK' if ssh_ok else 'FAILED'}")
