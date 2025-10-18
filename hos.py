# # import random
# # import uuid

# # class Patient:    
# #     def __init__(self, patient_name, patient_age, patient_disease):
# #         self.patient_name = patient_name
# #         self.patient_id = uuid.uuid4().hex[:3]  # Fixed typo: patien_id -> patient_id
# #         self.patient_age = patient_age
# #         self.patient_disease = patient_disease
        
# #     def __str__(self):
# #         return f'Name:{self.patient_name} ID:{self.patient_id} Age:{self.patient_age} Disease:{self.patient_disease}'
    
# # class Doctor:
# #     def __init__(self, doctor_name, specialization):
# #         self.doctor_name = doctor_name
# #         self.doctor_id = uuid.uuid4().hex[:6]
# #         self.specialization = specialization
        
# #     def __str__(self):
# #         return f'Name:{self.doctor_name} ID:{self.doctor_id} Specialization: {self.specialization}'
    
# # class Hospital:
# #     patients_list = []
# #     doctors_list = []
       
# #     def admit_patient(self, patient):
# #         # Check if patient already exists
# #         for existing_patient in self.patients_list:
# #             if existing_patient.patient_id == patient.patient_id:
# #                 print(f"Patient already exists with disease: {patient.patient_disease}")
# #                 return self.patients_list
# #         # If no duplicate found, append the patient
# #         self.patients_list.append(patient)
# #         print(f'Patient successfully admitted with ID: {patient.patient_id}')
# #         return self.patients_list
    
# # p1 = Patient("Kofi", 30, "Cholera")
# # doc1 = Doctor("PHILIP", "Surgeon")
# # hos = Hospital()
# # print(hos.admit_patient(p1))
# import uuid

# class Patient:    
#     def __init__(self, patient_name, patient_age, patient_disease):
#         self.patient_name = patient_name
#         self.patient_id = uuid.uuid4().hex[:8]  # Use 8 characters for better uniqueness
#         self.patient_age = patient_age
#         self.patient_disease = patient_disease
        
#     def __str__(self):
#         return f'Name:{self.patient_name} ID:{self.patient_id} Age:{self.patient_age} Disease:{self.patient_disease}'
    
#     def __repr__(self):
#         return self.__str__()  # Ensure detailed output in lists

# class Doctor:
#     def __init__(self, doctor_name, specialization):
#         self.doctor_name = doctor_name
#         self.doctor_id = uuid.uuid4().hex[:6]
#         self.specialization = specialization
        
#     def __str__(self):
#         return f'Name:{self.doctor_name} ID:{self.doctor_id} Specialization: {self.specialization}'
    
#     def __repr__(self):
#         return self.__str__()

# class Hospital:
#     def __init__(self):
#         self.patients_list = []  # Instance-level list to avoid sharing across hospitals
#         self.doctors_list = []
       
#     def admit_patient(self, patient):
#         # Check for duplicate patient_id
#         for existing_patient in self.patients_list:
#             if existing_patient.patient_id == patient.patient_id:
#                 print(f"Patient already exists with ID: {patient.patient_id} and disease: {patient.patient_disease}")
#                 return self.patients_list
#         # Admit new patient
#         self.patients_list.append(patient)
#         print(f'Patient successfully admitted with ID: {patient.patient_id}')
#         return self.patients_list
    
#     def get_patient_by_id(self, patient_id):
#         # Retrieve patient by ID
#         for patient in self.patients_list:
#             if patient.patient_id == patient_id:
#                 return patient
#         return None

# # Example usage
# hos = Hospital()

# # Create and admit first patient
# p1 = Patient("Kofi", 30, "Cholera")
# print("Admitting first patient:")
# print([str(p) for p in hos.admit_patient(p1)])

# # Create and admit second patient
# p2 = Patient("Ama", 25, "Malaria")
# print("\nAdmitting second patient:")
# print([str(p) for p in hos.admit_patient(p2)])

# # Try admitting a patient with the same ID (simulate duplicate)
# p3 = Patient("Yaw", 40, "Flu")
# p3.patient_id = p1.patient_id  # Force duplicate ID for testing
# print("\nTrying to admit patient with duplicate ID:")
# print([str(p) for p in hos.admit_patient(p3)])

# # Verify patient ID persistence
# print("\nRetrieving patient by ID:")
# retrieved_patient = hos.get_patient_by_id(p1.patient_id)
# if retrieved_patient:
#     print(f"Found patient: {retrieved_patient}")
# else:
#     print("Patient not found")
class Patient:
    def _init_(self, patient_id, name, age, disease):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.disease = disease
        self.doctor = None

    def _str_(self):
        return f"Patient ID: {self.patient_id}, Name: {self.name}, Age: {self.age}, Disease: {self.disease}"

class Doctor:
    def _init_(self, doctor_id, name, specialization):
        self.doctor_id = doctor_id
        self.name = name
        self.specialization = specialization

    def _str_(self):
        return f"Doctor ID: {self.doctor_id}, Name: {self.name}, Specialization: {self.specialization}"

class Hospital:
    def _init_(self):
        self.patients = {}
        self.doctors = {}

    def admit_patient(self, patient):
        self.patients[patient.patient_id] = patient
        print(f"Patient {patient.name} admitted successfully.")

    def assign_doctor(self, patient_id, doctor_id):
        if patient_id in self.patients and doctor_id in self.doctors:
            self.patients[patient_id].doctor = self.doctors[doctor_id]
            print(f"Doctor {self.doctors[doctor_id].name} assigned to Patient {self.patients[patient_id].name}.")
        else:
            print("Invalid patient or doctor ID.")

    def discharge_patient(self, patient_id):
        if patient_id in self.patients:
            print(f"Patient {self.patients[patient_id].name} discharged successfully")
            
hos = Hospital()  
p1 = Patient()
doc1 = Doctor()
doc2 = Doctor()
# print([str(p) for p in hos.admit_patient(p1)])

p2 = Patient()
# print([str(p) for p in hos.admit_patient(p2)])

p3 = Patient()
hos.admit_patient(p1)
# p3.patient_id = p2.patient_id
print("\nTrying to admit with duplicate ID")
# print([str(p) for p in hos.admit_patient(p3)])
print("\n")
# hos.add_doctor(doc1)
# print([str(p) for p in hos.add_doctor(doc1)])

# print([str(p) for p in hos.add_doctor(doc2)])