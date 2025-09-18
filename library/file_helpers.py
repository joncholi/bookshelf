from pathlib import Path
from library.book_class import Book

#read file and return list of sorted books by year
def get_books(file_name):
    file = Path(file_name)
    if file.exists():
        with open(file) as f:
            lines = f.read().splitlines()
        f.close()
        return make_sort_books(lines)
    else:
        print("No file found!")

#make list of books and sort them
def make_sort_books(list):
    a = []
    for item in list:
        book = Book.make_book(item)
        a.append(book)
        print(book.__str__())
    b = sort_books(a)
    return b

#sort books by year
def sort_books(books):
    b = sorted(books, key=lambda x: x.year, reverse=False)
    for c in b:
        print(c.__str__())
    return b

#helper to create table
def return_list(data):
    a = sort_books(data)
    b = []
    for x in a:
        b.append(x.to_list())
    return b

#write list of books to file
def write_file(file_name, books):
    file = Path(file_name)
    if file.exists():
        with open(file, "r+") as f:
            for line in books:
                f.write(line.__str__() + "\n")
            lines = f.read().splitlines()
        f.close()
        return lines
    else:
        print("No file found!")