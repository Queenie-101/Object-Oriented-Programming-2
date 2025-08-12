#create a class
class Library:
    #constrctor
    def __init__(self,books):
        #initialize the variable
        self.books=books
    #method 1-display the books
    def display_books(self):
        print("\nAvailable books:")
        for book in self.books:
            print(f"-{book}")
    #method 2-lend_book
    def lend_book(self,book_name):
        if book_name in self.books:
            self.books.remove(book_name)
            print(f"{book_name} has been lended out.")
        else:
            print(f"Sorry the book {book_name} is not available")
    #method 3 -return a book
    def return_book(self,book_name):
        self.books.append(book_name)
        print(f"The book {book_name} has been returned successfully")
    #method 4-add a book
    def add_book(self,book_name):
        self.books.append(book_name)
        print(f"The book '{book_name}' has been successfully added to the library")
    #object-run the class
library=Library(["Purple Hibiscus","Broken","Ogadinma","Things Fall Appart","Americana","Never Die","Still Believing"])
#main program
while True:
    print("\n========Library Menu=========")
    print("1. Display Books")
    print("2. Lend a book")
    print("3. Return a book")
    print("4. Add a book")
    print("5. Exit")
    #ask the user input
    choice=input("Enter your choice;")
    if choice=="1":
        library.display_books()
    elif choice=="2":
        book=input("Enter the name of the book to lend:")
        library.lend_book(book)
    elif choice=="3":
        book=input("Enter the name of the book to return:")
        library.return_book(book)
    elif choice=="4":
        book=input("Enter the name of the book to add:")
        library.add_book(book)
    elif choice=="5":
        print("Exiting.....")
        break
    else:
        print("Inalid option select 1 to 5.")