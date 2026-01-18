# ----------------------------Problem Statement-----------------------------------

'''
Docstring for oop_and_exceptions.Question_2

The Library Counter (Class vs. Instance Variables)

Concept: Class variables vs. Instance variables, Destructors.

Problem: Create a class Book.
        Each instance should have a title and author.
        The class must have a mechanism to track the total number of books currently in existence.
        Increment the count when a book is created (__init__).
        Decrement the count when a book is deleted/garbage collected (__del__).
        Implement a method get_total_books() that returns the current count.

'''

class Book:
    #class level variable
    total_count=0

    def __init__(self,title,author):
        self.title = title
        self.author = author
        # Increment the count whenever new instance is created
        Book.total_count+=1
        print(f"Book Added: {self.title}")

    def __del__(self):
        # Decrement the count whenever instance is deleted
        Book.total_count-=1
        print(f"Book Removed: {self.title}")


    @classmethod
    def get_total_books(cls):
        return cls.total_count

book1 = Book("Rich Dad Poor Dad","Elvish Bhai")
book2 = Book("Harry Potter", "J.K. Rolling")
print(Book.get_total_books())
del(book2)
print(Book.get_total_books())