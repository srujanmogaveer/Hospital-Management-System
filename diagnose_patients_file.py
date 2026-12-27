
import os
import django
import sys

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hospitalmanagement.settings')
django.setup()

from hospital import models

with open('diag_output_clean.txt', 'w', encoding='utf-8') as f:
    f.write("--- DIAGNOSTICS ---\n")
    all_patients = models.Patient.objects.all()
    f.write(f"Total Patients: {all_patients.count()}\n")

    active_patients = models.Patient.objects.filter(status=True)
    f.write(f"Active Patients (status=True): {active_patients.count()}\n")

    discharged_ids = list(models.PatientDischargeDetails.objects.all().values_list('patientId', flat=True))
    f.write(f"Discharged IDs: {discharged_ids}\n")

    visible_patients = active_patients.exclude(id__in=discharged_ids)
    f.write(f"Visible Patients in Discharge View: {visible_patients.count()}\n")

    for p in all_patients:
        status_str = "Active" if p.status else "Inactive"
        f.write(f" - ID: {p.id}, Name: {p.get_name}, Status: {status_str}, UserID: {p.user_id}\n")
    
    f.write("-------------------\n")
