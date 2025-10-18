class Book:
    
    def __init__(self, title, author, isbn, available_copies):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available_copies = available_copies
        
    def display_info(self):
        print(f"Title: {self.title}, Author: {self.author}, ISBN: {self.isbn}, Availabe Copies: {self.available_copies}")

class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []
        
    def borrow_book(self, book):
        if book.available_copies > 0:
            self.borrowed_books.append(book.title)
            book.available_copies -= 1
            
        else:
            print("No Book available")
    
    def return_book(self, book):
        if book.title in self.borrowed_books:
            self.borrowed_books.remove(book.title)
            book.available_copies += 1

class Library:
    books = []
    def add_book(self, book):
        self.books.append(book)
        
    def search_book(self, title):
        for book in self.books:
            if book.title == title:
                return book
            
    def display_book(self):
        if self.books == []:
            print('No book availabe')
        else:
            for book in self.books:
                book.display_info()
                
lib = Library()

b1 = Book("Harry Porta","Josephine Nketiaba", "123-151", 10)
b2 = Book("The Gods are not to be blamed","Josephine Nketiaba", "134-1672", 10)
b3 = Book("In the Chest of a Woman", "Kofi Antoh", "1512-672", 5)

lib.add_book(b1)
lib.add_book(b2)
lib.add_book(b3)

m1 = Member(123, "Joseph")
m2 = Member(213, "Mike")

borrow_book = lib.search_book("In the Chest of a Woman") #
if borrow_book:
    m1.borrow_book(borrow_book)
    m2.borrow_book(borrow_book)
    lib.display_book()
print("\n")

if borrow_book:
    m1.return_book(borrow_book)
    lib.display_book()
print("\n")

print(m2.borrowed_books)

print("\n")

print(m1.borrowed_books)

b1.display_info()
b2.display_info()
b3.display_info()