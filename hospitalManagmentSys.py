import random
import uuid

class Patient:    
    def __init__(self, patient_name, patient_age, patient_disease):
        self.patient_name = patient_name
        self.patient_id = uuid.uuid4().hex[:8]
        self.patient_age = patient_age
        self.patient_disease = patient_disease
        
    def __str__(self):
        return f'Name: {self.patient_name} ID: {self.patient_id} Age: {self.patient_age} Disease: {self.patient_disease}'
    
class Doctor:
    def __init__(self, doctor_name, specialization):
        self.doctor_name = doctor_name
        self.doctor_id = uuid.uuid4().hex[:8]
        self.specialization = specialization
        
    def __str__(self):
        return f'Name: {self.doctor_name} ID: {self.doctor_id} Specialization: {self.specialization}'
    
   
class Hospital():
    patients_list = []
    doctors_list = []
       
    def admit_patient(self, patient):
        for i in self.patients_list:
            if i.patient_id == patient.patient_id:
                print(f"Patient already exit with ID: {patient.patient_id} and Disease: {patient.patient_disease}")
                return self.patients_list
        self.patients_list.append(patient)
        print(f'Patient successfully admitted with ID:{patient.patient_id}')
        return self.patients_list
    
    def add_doctor(self, doctor):
        for i in self.doctors_list:
            if i.doctor_id == doctor.doctor_id:
                print(f'Doctor already exist with ID: {doctor.doctor_id} and Specialization: {doctor.specialization}')
                return self.doctors_list
        self.doctors_list.append(doctor)
        print(f'Doctor successfully added with ID: {doctor.doctor_id} and Specialization: {doctor.specialization}')
        return self.doctors_list
    
    def assign_doctor(self, patient_id, doctor_id):
        # patient_id = patient_id.patient_id
        # doctor_id = doctor_id.doctor_id
        if patient_id.patient_id in self.patients and doctor_id.doctor_id in self.doctors:
            self.patients[patient_id].doctor = self.doctors[doctor_id]
            print(f"Doctor {self.doctors[doctor_id].name} assigned to Patient {self.patients[patient_id].name}.")
        else:
            print("Invalid patient or doctor ID.")


        
    







    
hos = Hospital()  
p1 = Patient("Kofi", 30, "Cholera")
doc1 = Doctor("PHILIP", "Surgeon")
doc2 = Doctor("SAMUEL", "Therapist")
# print([str(p) for p in hos.admit_patient(p1)])

p2 = Patient("Adwoa", 25, "Cholera")
print([str(p) for p in hos.admit_patient(p2)])

p3 = Patient("Adwoa", 25, "Cholera")
# p3.patient_id = p2.patient_id
print("\nTrying to admit with duplicate ID")
print([str(p) for p in hos.admit_patient(p3)])
print("\n")
# hos.add_doctor(doc1)
print([str(p) for p in hos.add_doctor(doc1)])

print([str(p) for p in hos.add_doctor(doc2)])

