class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False
        self.is_returned = False

    def borrow(self):
        if not self.is_borrowed:
            self.is_borrowed = True
            self.is_returned = False
            print("Book borrowed")

    def return_book(self):
        if self.is_borrowed:
            self.is_borrowed = False
            self.is_returned = True
            print("Book returned")

    def __str__(self):
        return f"{self.title} by {self.author}"


b1 = Book("Matilda", "Roald Dahl")

print(b1)

b1.borrow()

print(b1.is_borrowed)

b1.return_book()

print(b1.is_returned)