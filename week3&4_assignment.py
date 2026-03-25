# program 1: Create a class of Bike and Engine and map to mimic a real-world bike object. (Put a thought on how to do it.)
class Engine:
    def __init__(self,engine_type,cc):
        self.engine_type=engine_type
        self.cc=cc
    def enigine_start():
        print("engine start.......")
    def enigine_stop():
        print("engine stop.........")
class Bike:
    def __init__(self,brand,nameofbike,engine):
        self.brand=brand
        self.name=nameofbike
        self.engine=engine
    def start_bike(self):
        print(f'{self.name} bike is started..............')
    def stop_bike(self):
        print(f"{self.name} bike is stoped................")
    def bike_details(self):
        print(f"Bike name: {self.name}\nBike Brand: {self.brand}")
        print(f"Bike cc: {self.engine.cc}\nBike Engine Type:{self.engine.engine_type}")
engine=Engine("petrol",250)
obj=Bike("Bajaj","R15",engine)
obj.bike_details()

# program 2:OOP code to display, lend and receive the books from students in a library.
class Library:
    def __init__(self, books):
        self.books = books
        self.lent_books = {}  

    def display_books(self):
        print("Available books:")
        for book in self.books:
            if book not in self.lent_books:
                print(book)

    def lend_book(self, book, student):
        if book in self.books and book not in self.lent_books:
            self.lent_books[book] = student
            print(f"{book} has been lent to {student}")
        else:
            print(f"{book} is not available")

    def return_book(self, book, student):
        if book in self.lent_books and self.lent_books[book]==student:
            self.lent_books[book]=None
            print(f"{student} returned {book}")
        else:
            print("Invalid return attempt")

lib = Library(["python","java","C++","data Science"])

lib.display_books()
lib.lend_book("python","Darshan")
lib.display_books()
lib.return_book("python","Darshan")
lib.display_books()


# program 3:Write a program to generate Fibonacci numbers using a generator.

def fib(n):
    a=0
    b=1
    c=0
    while n>c:
        yield a
        a,b=b,a+b
        c+=1
g=fib(5)
for num in g:
    print(num)

# program 5:Write a program that takes a list and iterates it from the reverse direction. (Write iterator class for this)
class ReverseListIterator:
    def __init__(self, lst):
        self.lst=lst
        self.index=len(lst) 
    def __iter__(self):
        return self
    def __next__(self):
        if self.index == 0:
            raise StopIteration
        self.index -= 1
        return self.lst[self.index]

original_list = [10, 20, 30, 40, 50]
rev_iter = list(ReverseListIterator(original_list))
print(rev_iter)