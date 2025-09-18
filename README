# Bookshelf

## Overview
Bookshelf is a Python application featuring a graphical user interface built with Tkinter. The app is designed to be simple.

## Project Structure
```
bookshelf/
├── main.py
├── Makefile
├── library.txt
├── README.md
└── library/
    ├── book_class.py
    ├── file_helpers.py
    └── ui_helpers.py
```

### File Descriptions

- **main.py**  
  Entry point of the application. Handles command-line arguments and initializes the main window.

- **library/book_class.py**  
  Defines the `Book` class and related data structures for representing books.

- **library/file_helpers.py**  
  Contains helper functions for file operations, such as loading and saving book data.

- **library/ui_helpers.py**  
  Contains helper functions for building the user interface, including window creation and widget management.

- **Makefile**  
  Automates running and cleaning the project.

- **library.txt**  
  This file contains the initial book data used by the application.  
  Each line represents a book in the following format:
  ```
  Title/Writer/ISBN/Year
  ```
  Example:
  ```
  Idiot/Fyodor Dostoyevsky/9780850670356/1971
  Moby Dick/Herman Melville/9781974305032/1981
  ```
  **The application expects this format for the staring**

- **README.md**  
  Project documentation (this file).

## Requirements

- Python 3.x

## How to Run

1. Ensure Python is installed.
2. Open a terminal and navigate to the project directory.

### Using Makefile
```
make run
```

### Running Directly with Python

- To run the application and open a specific file:
  ```
  python main.py library.txt
  ```
  Replace `library.txt` with the .txt file you want use as library. Remember correct format for data!
  


## Cleaning Up

To remove generated files (like `__pycache__`), run:
```
make clean
```

---

Feel free to further customize this README for your needs!