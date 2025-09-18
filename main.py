import sys
from tkinter import Tk
from library.ui_helpers import build_main_window

file_name = ""

def main():
    if len(sys.argv) > 1:
        file_name = sys.argv[1]
        
        master = Tk()
        build_main_window(master, file_name)
        master.mainloop()
    else:
        print("No file given!")

if __name__ == '__main__':
    main()