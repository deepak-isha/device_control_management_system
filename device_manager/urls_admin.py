from django.urls import path
from django.contrib import admin
from django.shortcuts import redirect, get_object_or_404
from device_manager.models import MeterDevice, RaspberryPi

def toggle_meter_active(request, pk):
    meter = get_object_or_404(MeterDevice, pk=pk)
    meter.is_active = not meter.is_active
    meter.save()
    return redirect(request.META.get('HTTP_REFERER', '/admin/device_manager/meterdevice/'))

def toggle_pi_active(request, pk):
    pi = get_object_or_404(RaspberryPi, pk=pk)
    pi.is_active = not pi.is_active
    pi.save()
    return redirect(request.META.get('HTTP_REFERER', '/admin/device_manager/raspberrypi/'))

urlpatterns = [
    path('device_manager/meterdevice/<int:pk>/toggle_active/', toggle_meter_active, name='toggle_meter_active'),
    path('device_manager/raspberrypi/<int:pk>/toggle_active/', toggle_pi_active, name='toggle_pi_active'),
]
