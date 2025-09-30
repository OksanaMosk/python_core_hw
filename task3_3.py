from abc import ABC, abstractmethod

class Printable(ABC):

    @abstractmethod
    def print(self):
        pass


class Book(Printable):
    def __init__(self, name):
        self.name = name

    def print(self):
        print(self.name)


class Magazine(Printable):
    def __init__(self, name):
        self.name = name

    def print(self):
        print(self.name)

class Main:
    printable_list=[]

    @classmethod
    def add(cls,item):
        if isinstance (item,(Book,Magazine)):
            cls.printable_list.append(item)

    @classmethod
    def  show_all_magazines(cls):
        books=[item for item in cls.printable_list if isinstance(item, Magazine)]
        for book in books:
            book.print()
    @classmethod
    def show_all_books(cls):
        mags=[item for item in cls.printable_list if isinstance(item, Book)]
        for mag in mags:
            mag.print()




mag1=Magazine("MAG1")
mag2=Magazine("MAG2")
mag3=Magazine("MAG3")

bk1=Book("BOOK1")
bk2=Book("BOOK2")
bk3=Book("BOOK3")
bk4=Book("BOOK4")



Main.add(bk1)
Main.add(mag3)
Main.add(bk2)
Main.add(mag1)
Main.add(bk3)

Main.add(Magazine('Magazine1'))
Main.add(Book('Book1'))
Main.add(Magazine('Magazine3'))
Main.add(Magazine('Magazine2'))
Main.add(Book('Book2'))
Main.add('QQQQQQQQQQQQQ')

print('-' *40)
print(f'All Books:'.upper())
Main.show_all_books()
print('-' *40)
print(f'All Magazines:'.upper())
Main.show_all_magazines()
print('-' *40)


# python task3_3.py