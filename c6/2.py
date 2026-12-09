class Publisher:
    def __init__(self,id,name):
        self.id=id
        self.name=name
    def display(self):
        print("Publisher ID:",self.id)
        print("Publisher Name:",self.name)
class Book(Publisher):
    def __init__(self,id,name,title,author):
        super().__init__(id,name)
        self.title=title
        self.author=author
    def display(self):
        super().display()
        print("Book Title:",self.title)
        print("Author:",self.author)
class Python(Book):
    def __init__(self,id,name,title,author,price,pages):
        super().__init__(id,name,title,author)
        self.price=price
        self.pages=pages
    def display(self):
        super().display()
        print("Price:",self.price)
        print("Number of Pages:",self.pages)
id=int(input("Enter publisher id:"))
name=input("Enter publisher name:")
title=input("Enter book title:")
author=input("Enter author name:")
price=int(input("Enter book price:"))
pages=int(input("Enter number of pages:"))
p=Python(id,name,title,author,price,pages)
print("\nBook Details")
p.display()