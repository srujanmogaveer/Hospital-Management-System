
import os
import django
from datetime import date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hospitalmanagement.settings')
django.setup()

from hospital import models

print("--- DEBUGGING SYMPTOMS ---")
patients = models.Patient.objects.filter(status=True)

for p in patients:
    print(f"Patient: {p.get_name} (User ID: {p.user.id})")
    print(f"  Current DB Symptoms: {p.symptoms}")
    
    # Check appointments
    appts = models.Appointment.objects.filter(patientId=p.user.id)
    print(f"  Total Appointments found: {appts.count()}")
    
    for a in appts:
        print(f"    - Appt ID: {a.id}, Date: {a.appointmentDate}, Status: {a.status}, Desc: '{a.description}'")
        
    # Check logic used in view
    try:
        latest_appt = models.Appointment.objects.filter(patientId=p.user.id, status=True).latest('appointmentDate')
        print(f"  [LOGIC CHECK] Latest Approved Appt: {latest_appt.description} on {latest_appt.appointmentDate}")
    except models.Appointment.DoesNotExist:
        print("  [LOGIC CHECK] No approved appointment found. Fallback to DB symptoms.")
        
    print("-" * 30)
