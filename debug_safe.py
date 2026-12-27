
import os
import django
import sys

# Force UTF-8 encoding for stdout
sys.stdout.reconfigure(encoding='utf-8')

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hospitalmanagement.settings')
django.setup()

from hospital import models

with open('debug_output_final.txt', 'w', encoding='utf-8') as f:
    f.write("--- DIAGNOSTICS START ---\n")
    
    # 1. Check Patients
    patients = models.Patient.objects.all()
    f.write(f"Total Patients: {patients.count()}\n")
    for p in patients:
        f.write(f"Patient: {p.get_name} (ID: {p.id}, UserID: {p.user.id}, Status: {p.status})\n")
    
    f.write("\n")

    # 2. Check Appointments
    appts = models.Appointment.objects.all()
    f.write(f"Total Appointments: {appts.count()}\n")
    for a in appts:
        f.write(f"Appt ID: {a.id} | PatientID: {a.patientId} | DoctorID: {a.doctorId} | Status: {a.status} | Desc: {a.description}\n")

    f.write("--- DIAGNOSTICS END ---\n")
