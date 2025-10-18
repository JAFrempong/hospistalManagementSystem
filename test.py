class Book:
    def __init__(self, title, author, isbn, available_copies):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available_copies = available_copies

    def display_info(self):
        print(f"Title: {self.title}, Author: {self.author}, ISBN: {self.isbn}, Available Copies: {self.available_copies}")

class Member():
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []

#     def borrow_book(self, book):
#         if book.available_copies > 0:
#             book.available_copies -= 1
#             self.borrowed_books.append(book.title)
#         else:
#             print("Book not available")

#     def return_book(self, book):
#         if book.title in self.borrowed_books:
#             book.available_copies += 1
#             self.borrowed_books.remove(book.title)

# class Library(Book):
#     books = []
#     def add_book(self, book):
#         self.books.append(book)

#     def search_book(self, title):
#         for book in self.books:
#             if book.title.lower() == title.lower():
#                 print (book)
#                 return book
#         print("Not Avialable")
#         return None

#     def display_books(self):
#         if self.books == []:
#             print("No books in the library.")
#         else:
#             # for book in self.books:
#             Book.display_info()

# # library =Library()
# # book1 = Book("Python Programming", "John Doe", "1234567890", 5)
# # book2 = Book("Data Structures", "Jane Smith", "0987654321", 3)
# # book3 = Book("Algorithms", "Alice Johnson", "1122334455", 2)
# # library.add_book(book1)
# # library.add_book(book2)
# # library.add_book(book3)
# # mem1 = Member(123, "Steve")
# # mem1 = Member(312, "Josep")
# # if library.search_book("Python Programming"):
# #     mem1.borrow_book("Python Programming")
# #     library.display_books()


# library = Library()

#     # Create at least three books and add them to the library

# book1 = Book("Python Programming", "John Doe", "1234567890", 5)
# book2 = Book("Data Structures", "Jane Smith", "0987654321", 3)
# book3 = Book("Algorithms", "Alice Johnson", "1122334455", 2)
# library.add_book(book1)
# library.add_book(book2)
# library.add_book(book3)

#     # Create two members
# member1 = Member(1, "Bob")
# member2 = Member(2, "Charlie")


#     # Display initial state
# print("Initial Library Inventory:")
# library.display_books()
# print("\nMember 1 Borrowed Books:", member1.borrowed_books)
# print("Member 2 Borrowed Books:", member2.borrowed_books)
# print("\n")

#     # Member 1 borrows a book
# book = library.search_book("Python Programming")
# if book:
#     member1.borrow_book(book)
#     print("After Member 1 borrows 'Python Programming':")
#     library.display_books()
#     print("\nMember 1 Borrowed Books:", member1.borrowed_books)
#     print("Member 2 Borrowed Books:", member2.borrowed_books)
#     print("\n")

# book = library.search_book("Python Programing")
# # print(book)
#     # Member 2 borrows a book
#     # book = library.search_book("Data Structures")
#     # if book:
#     #     member2.borrow_book(book)
#     # print("After Member 2 borrows 'Data Structures':")
#     # library.display_books()
#     # print("\nMember 1 Borrowed Books:", member1.borrowed_books)
#     # print("Member 2 Borrowed Books:", member2.borrowed_books)
#     # print("\n")

#     # Member 1 returns a book
#     # book = library.search_book("Python Programming")
#     # if book:
#     #     member1.return_book(book)
#     # print("After Member 1 returns 'Python Programming':")
#     # library.display_books()
#     # print("\nMember 1 Borrowed Books:", member1.borrowed_books)
#     # print("Member 2 Borrowed Books:", member2.borrowed_books)
#     # print("\n")

#     # Attempt to borrow a book with no copies (first reduce copies to 0 for demonstration)
#     # book3.available_copies = 0  # Simulate no copies available
#     # member2.borrow_book(book3)
#     # print("After attempting to borrow 'Algorithms' (no copies):")
#     # library.display_books()
#     # print("\nMember 1 Borrowed Books:", member1.borrowed_books)
#     # print("Member 2 Borrowed Books:", member2.borrowed_books)

# def welcome_student():
#     name = input("Enter your name: ")
#     course = input("Enter your course: ")
#     print(f'Welcome {name} to {course}')
    
# welcome_student()
# class Hospital:
#     def __init__(self):
#         self.doctors = {} # empty dic, this is going to store doc.objects
#         self.patients = {} # empty dic, this is going to store doc.objects

#     def admit_patient(self, patient):
#         self.patients[patient.patient_id] = patient # add paatient id as key and patient as object
#         print(f"Patient: {patient.name} with ID: {patient.patient_id} successfully admitted.")

#     def add_doctor(self, doctor):
#         self.doctors[doctor.doctor_id] = doctor # add doctor to diction using the doctor_id as key


class Practice:
    def __init__(self, id, name):
        self.a_id = id
        self.b_name = name
        
class Hospital:
    def __init__(self):
        self.doctors = {} # empty dic, this is going to store doc.objects
        self.patients = {} # empty dic, this is going to store doc.objects
    def __str__(self):
        return str(self.patients)
    def admit_patient(self, patient):
        self.patients[patient.a_id] = patient # add paatient id as key and patient as object
        print(f"Patient: {patient.b_name} with ID: {patient.a_id} successfully admitted.")

    def add_doctor(self, doctor):
        self.doctors[doctor.a_id] = doctor # add doctor to diction using the doctor_id as key
        

hos = Hospital() 
ex = Practice(12343, "John")
hos.admit_patient(ex)
print(hos.patients)
(hos.__str__())