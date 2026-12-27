
import os
import django
import sys

sys.stdout.reconfigure(encoding='utf-8')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hospitalmanagement.settings')
django.setup()

from hospital import models
from django.contrib.auth.models import User

print("--- SEARCH FOR 'dark circles' ---")
appts = models.Appointment.objects.filter(description__icontains='dark')
print(f"Found {appts.count()} appointments matching 'dark'")
for a in appts:
    print(f"MATCH: ApptID {a.id}, PatientID {a.patientId}, Status {a.status}, Date {a.appointmentDate}, Desc '{a.description}'")

print("\n--- ALL USERS ---")
users = User.objects.all()
for u in users:
    print(f"User ID: {u.id}, Username: {u.username}, First: {u.first_name}, Last: {u.last_name}")

print("\n--- ALL PATIENTS ---")
patients = models.Patient.objects.all()
for p in patients:
    print(f"Patient ID: {p.id}, Linked User ID: {p.user.id}, Name: {p.get_name}")

