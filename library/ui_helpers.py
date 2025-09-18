import library.file_helpers as fh
import library.book_class as bc
from tkinter import *
from tkinter import messagebox
from tkinter.ttk import *


def build_main_window(master, file):
    master.geometry("300x400")
    master.title("Main Window")
    master.columnconfigure(0, weight = 1)


    Button(master, text="Add Book", command=lambda: open_add_book_window(master, file)).grid(row=0, column=0, padx=20, pady=20, sticky="WENS")
    Button(master, text="Show Books", command=lambda: open_print_window(master, file)).grid(row=1, column=0, padx=20, pady=20, sticky="WENS")
    Button(master, text="Quit", command=master.destroy).grid(row=2, column=0, padx=20, pady=20, sticky="WENS")

def open_add_book_window(master, file):
    win = Toplevel(master)
    win.title("Add Book")
    Label(win, text="Title:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
    title_entry = Entry(win)
    title_entry.grid(row=0, column=1, padx=5, pady=5)

    Label(win, text="Writer:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
    writer_entry = Entry(win)
    writer_entry.grid(row=1, column=1, padx=5, pady=5)

    Label(win, text="ISBN:").grid(row=2, column=0, sticky="w", padx=5, pady=5)
    isbn_entry = Entry(win)
    isbn_entry.grid(row=2, column=1, padx=5, pady=5)

    Label(win, text="Year:").grid(row=3, column=0, sticky="w", padx=5, pady=5)
    year_entry = Entry(win)
    year_entry.grid(row=3, column=1, padx=5, pady=5)

    def save_book():    
        title = title_entry.get()
        writer = writer_entry.get()
        isbn = isbn_entry.get()
        year = year_entry.get()

        response = messagebox.askyesno("Add book", f"You want to add this book? \n Title: {title} \n Writer: {writer} \n ISBN: {isbn} \n Year: {year}")
        if not response:
            win.destroy()
            return
        try:
            new_book = bc.Book(title, writer, isbn, year)
            old_books = fh.get_books(file)
            old_books.append(new_book)
            old_books = fh.sort_books(old_books)
            fh.write_file(file, old_books)
        except ValueError:
            messagebox.showerror("ValueError", f"Year must be only numbers! Wrong value '{year}'")
        win.destroy()
        open_print_window(master, file)

    Button(win, text="Save", command=save_book).grid(row=4, column=0, columnspan=2, pady=10)

def open_print_window(master, file):
    win = Toplevel(master)
    win.title("Bookshelf")
    Table(win, fh.return_list(fh.get_books(file)))


class Table:
    def __init__(self,win,data):
        
        total_rows = len(data)
        total_columns = len(data[0])

        for i in range(total_rows):
            for j in range(total_columns):
                
                self.e = Entry(win, width=20,
                               font=('Arial',16,'bold'))
                
                self.e.grid(row=i, column=j)
                self.e.insert(END, data[i][j])