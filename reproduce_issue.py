
import os
import django
from datetime import date, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hospitalmanagement.settings')
django.setup()

from django.contrib.auth.models import User
from hospital.models import Doctor, Patient, Appointment, PatientDischargeDetails, ChatMessage

def run():
    print("Setting up test data...")
    # Clean up
    User.objects.filter(username='test_doctor').delete()
    User.objects.filter(username='test_patient').delete()

    # Create Doctor
    doc_user = User.objects.create_user(username='test_doctor', password='password')
    doctor = Doctor.objects.create(user=doc_user, address='Test Addr', mobile='1234567890', department='Cardiologist', status=True)
    print(f"Created Doctor: {doctor}")

    # Create Patient
    pat_user = User.objects.create_user(username='test_patient', password='password')
    patient = Patient.objects.create(user=pat_user, address='Test Addr', mobile='0987654321', admitDate=date(2023, 1, 1), status=True)
    print(f"Created Patient: {patient}")

    # 1. Book Appointment 1
    appt1 = Appointment.objects.create(
        patientId=pat_user.id,
        doctorId=doctor.user.id,
        patientName=pat_user.first_name,
        doctorName=doc_user.first_name,
        appointmentDate=date(2023, 1, 1),
        description="First appointment",
        status=True # Approved
    )
    
    # Sync Patient (Simulate approve_appointment_view)
    patient.assignedDoctorId = doctor.user.id
    patient.status = True
    patient.admitDate = appt1.appointmentDate
    patient.save()
    print(f"Appointment 1 Approved. Patient AdmitDate: {patient.admitDate}")

    # Check Chat
    is_discharged = PatientDischargeDetails.objects.filter(patientId=patient.id, admitDate=patient.admitDate).exists()
    print(f"Is Discharged (Should be False): {is_discharged}")
    
    # 2. Discharge Patient
    pDD = PatientDischargeDetails.objects.create(
        patientId=patient.id,
        patientName=patient.get_name,
        assignedDoctorName=doctor.get_name,
        address=patient.address,
        mobile=patient.mobile,
        symptoms="Cured",
        admitDate=patient.admitDate,
        releaseDate=date.today(),
        daySpent=1,
        roomCharge=100,
        medicineCost=100,
        doctorFee=100,
        OtherCharge=0,
        total=300
    )
    print(f"Patient Discharged. PDD AdmitDate: {pDD.admitDate}")

    # Check Chat
    is_discharged = PatientDischargeDetails.objects.filter(patientId=patient.id, admitDate=patient.admitDate).exists()
    print(f"Is Discharged (Should be True): {is_discharged}")

    # 3. Re-book Appointment 2
    appt2 = Appointment.objects.create(
        patientId=pat_user.id,
        doctorId=doctor.user.id,
        patientName=pat_user.first_name,
        doctorName=doc_user.first_name,
        appointmentDate=date(2023, 2, 1), # NEW DATE
        description="Second appointment",
        status=True # Approved
    )

    # Sync Patient (Simulate approve_appointment_view)
    patient.assignedDoctorId = doctor.user.id
    patient.status = True
    patient.admitDate = appt2.appointmentDate
    patient.save()
    print(f"Appointment 2 Approved. Patient AdmitDate: {patient.admitDate}")

    # Check Chat
    # This is the logic in send_message
    is_discharged_new = PatientDischargeDetails.objects.filter(patientId=patient.id, admitDate=patient.admitDate).exists()
    print(f"Is Discharged (Should be False): {is_discharged_new}")

    if is_discharged_new:
        print("FAIL: Chat is still blocked.")
        exit(1)
    else:
        print("SUCCESS: Chat is enabled.")
        exit(0)

if __name__ == '__main__':
    run()
