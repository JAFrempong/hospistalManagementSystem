
#PATIENT CLASS
class Patient:
    def __init__(self, patient_id, name, age, disease):# init constructor
        self.patient_id = patient_id 
        self.name = name
        self.age = age
        self.disease = disease
        self.assigned_doctor = None
        
        
#DOCTOR CLASS
class Doctor:
    def __init__(self, doctor_id, name, specialization):

        self.doctor_id = doctor_id
        self.name = name
        self.specialization = specialization
        
        

class Hospital:
    def __init__(self): 
        self.doctors = {} 
        self.patients = {} 
        
        

    def admit_patient(self, patient):
        if patient.patient_id in self.patients:
            print('Patient already exist with ID')
        
        self.patients[patient.patient_id] = patient 
        print(f"Patient: {patient.name} with ID: {patient.patient_id} successfully admitted.")



    def add_doctor(self, doctor):
        if doctor.doctor_id in self.doctors:
            print("ID already exist")
            
        self.doctors[doctor.doctor_id] = doctor 
        

    def assign_doctor(self, patient_id, doctor_id):
        for i in self.patients:
            try:
                if patient_id not in self.patients and doctor_id not in self.doctors: 
                    print("Wrong patient ID or doctor ID. CHECK IDs WELL!")
                    print("Incorrect patient ID")
            except KeyError:
                self.patients[patient_id].assigned_doctor = self.doctors[doctor_id]
                print(f"Doctor: {self.doctors[doctor_id].name} assigned to Patient: {self.patients[patient_id].name}.")
    

# DISCARGE PATIENT METHOD 
    def discharge_patient(self, patient_id):
        if patient_id in self.patients:
            print(f"Patient {self.patients[patient_id].name} with ID {self.patients[patient_id].patient_id} discharged.")
            del self.patients[patient_id]
        else:
            print("Patient ID not found.")
            


    def show_patients(self):
        if not self.patients: 
            print("No patient available")
        for patient in self.patients.values():
                print(f"Patient ID: {patient.patient_id}, Name: {patient.name}, Age: {patient.age}, Disease: {patient.disease}, Assigned Doctor: {patient.assigned_doctor.name}")

             


print("\n** ***** ***** ***** ***** ***** ***** ***** ***** **\n      OCR3 GROUP1 HOSPITAL MANAGEMENT SYSTEM\n** ***** ***** ***** ***** ***** ***** ***** ***** **\n")

hospital = Hospital()

doctor1 = Doctor("MBChB 101", "Dr. Yeboah", "Cardiology")
doctor2 = Doctor("MBChB 102", "Dr. Frempong", "Neurology")
hospital.add_doctor(doctor1)
hospital.add_doctor(doctor2)

patient1 = Patient(101, "Jane Nkrabia", 25, "Headache")
patient2 = Patient(102, "John Nsia", 30, "Migraine")

print("_ _ _ADMITTING PATIENTS_ _ _")
hospital.admit_patient(patient1)
hospital.admit_patient(patient2)

print("\n_ _ _ASSIGNING DOCTORS TO PATIENTS_ _ _")
hospital.assign_doctor(101, "MBChB 101")
hospital.assign_doctor(103, "MBChB 102")


print("\n_ _ _SHOWING PATIENTS DETAILS AFTER ASSIGNING DOCTOR_ _ _")
hospital.show_patients()

print("\n_ _ _DISCHARGING OF PATIENTS_ _ _")
hospital.discharge_patient(101)

print("\n_ _ _SHOWING PATIENTS DETAILS AFTER DISCHARGING_ _ _")
hospital.show_patients()
