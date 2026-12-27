
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hospitalmanagement.settings')
django.setup()

from hospital import models

print("--- DIAGNOSTICS ---")
all_patients = models.Patient.objects.all()
print(f"Total Patients: {all_patients.count()}")

active_patients = models.Patient.objects.filter(status=True)
print(f"Active Patients (status=True): {active_patients.count()}")

discharged_ids = models.PatientDischargeDetails.objects.all().values_list('patientId', flat=True)
print(f"Discharged IDs: {list(discharged_ids)}")

visible_patients = active_patients.exclude(id__in=discharged_ids)
print(f"Visible Patients in Discharge View: {visible_patients.count()}")

for p in visible_patients:
    print(f" - ID: {p.id}, Name: {p.get_name}, Status: {p.status}")

print("-------------------")
