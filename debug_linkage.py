
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hospitalmanagement.settings')
django.setup()

from hospital import models

print("--- FULL APPOINTMENT DUMP ---")
all_appts = models.Appointment.objects.all()
print(f"Total Appointments in DB: {all_appts.count()}")
for a in all_appts:
    print(f"Appt ID: {a.id} | PatientID (in Appt): {a.patientId} | DoctorID: {a.doctorId} | Status: {a.status} | Date: {a.appointmentDate}")

print("\n--- PATIENT DUMP ---")
all_patients = models.Patient.objects.all()
for p in all_patients:
    print(f"Patient Name: {p.get_name} | Patient Model ID: {p.id} | User ID: {p.user.id}")

print("\n--- LINKAGE CHECK ---")
for p in all_patients:
    user_id_appts = models.Appointment.objects.filter(patientId=p.user.id).count()
    patient_id_appts = models.Appointment.objects.filter(patientId=p.id).count()
    print(f"Patient {p.get_name}: Found {user_id_appts} appts via UserID, {patient_id_appts} appts via PatientID")
