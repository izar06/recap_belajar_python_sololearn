from pembatas import Pembatas
Pembatas.contoh(1)
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    # regular method
    def describe_book(self):
        print(self.title, 'by', self.author)

    # class method
    @classmethod
    def books_in_series(cls, series_name, number_of_books):
        print('There are', number_of_books, 'books in the', series_name, 'series.')


# Creating an instance of Book
my_book = Book("Harry Potter and the Sorcerer's Stone", "J.K. Rowling")

# Using the instance method to describe the book
my_book.describe_book()

# Using the class method to display information about the series
Book.books_in_series("Harry Potter", 7)

Pembatas.contoh(2)
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    # regular method
    def describe_book(self):
        print(self.title, 'by', self.author)

    # class method
    @classmethod
    def books_in_series(cls, series_name, number_of_books):
        print('There are', number_of_books, 'books in the', series_name, 'series.')

# Creating an instance of Book
my_book = Book("Harry Potter and the Sorcerer's Stone", "J.K. Rowling")

# Using the instance method to describe the book
my_book.describe_book()

# calling the class method on the instance
my_book.books_in_series("Harry Potter", 7)


Pembatas.contoh(3)
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    # regular method
    def describe_book(self):
        print(self.title, 'by', self.author)

    # class method
    @classmethod
    def books_in_series(cls, series_name, number_of_books):
        print('There are', number_of_books, 'books in the', series_name, 'series.')

# Creating an instance of Book
my_book = Book("Harry Potter and the Sorcerer's Stone", "J.K. Rowling")

# Using the instance method to describe the book
my_book.describe_book()

# calling the class method on the instance
my_book.books_in_series("Harry Potter", 7)

Pembatas.contoh(4)
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    # regular method
    def describe_book(self):
        print(self.title, 'by', self.author)

    # static method
    @staticmethod
    def books_in_series(series_name, number_of_books):
        print('There are', number_of_books, 'books in the', series_name, 'series.')

# Creating an instance of Book
my_book = Book("Harry Potter and the Sorcerer's Stone", "J.K. Rowling")

# Using the instance method to describe the book
my_book.describe_book()

# calling the static method
Book.books_in_series("Harry Potter", 7)
