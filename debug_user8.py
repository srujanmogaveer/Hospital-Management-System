
import os
import django
import sys

sys.stdout.reconfigure(encoding='utf-8')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hospitalmanagement.settings')
django.setup()

from django.contrib.auth.models import User
from hospital import models

with open('debug_user8.txt', 'w', encoding='utf-8') as f:
    try:
        u = User.objects.get(id=8)
        f.write(f"User 8 found: {u.username} | {u.first_name} {u.last_name}\n")
    except User.DoesNotExist:
        f.write("User 8 DOES NOT EXIST.\n")

    f.write("\nSearching for 'dark circles' appointment again:\n")
    appts = models.Appointment.objects.filter(description__icontains='dark')
    for a in appts:
        f.write(f"Appt {a.id} | PatientID: {a.patientId} | Status: {a.status}\n")

    f.write("\nChecking Prajwal (User 11) appointments:\n")
    prajwal_appts = models.Appointment.objects.filter(patientId=11)
    f.write(f"Count: {prajwal_appts.count()}\n")
