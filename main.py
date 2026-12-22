class Book:
    def __init__(self,title,author):
        self.title=title
        self.author=author
        self.is_borrowed=False

    def borrow(self):
        if self.is_borrowed==False:

            self.is_borrowed=True
            print(f"The book '{self.title}' by {self.author} has been borrowed.")
        else:
            print("Sorry, this book is not available.")

    def return_book(self):
        if self.is_borrowed == True:
            self.is_borrowed=False
            print(f"The book '{self.title}'by {self.author}has been returned.")
        else:
            print(f"The book '{self.title}' was not borrowed.")

        book1 =Book("Things Fall Apart","Chinua Achebe")
        book2 = Book("The Great Gatsby","F. Scott Fitzgerald")
        book3 = Book("1984","George Orwell")
        book4 =Book("To Kill a Mockingbird","Harper Lee")

        book1.borrow()
        book3.borrow()

        book4.return_book()

        print(book4.title,"Available:",not book4.is_borrowed)
        print(book2.title,"Available:",not book2.is_borrowed)      