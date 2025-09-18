class Book:
  def __init__(self, title, writer, isbn, year):
    self.title = title
    self.writer = writer
    self.isbn = isbn
    self.year = int(year)
    
  def __str__(self):
        return f"{self.title}/{self.writer}/{self.isbn}/{self.year}"
  
  def to_list(self):
        return [self.title, self.writer, self.isbn, self.year]
  
  @staticmethod
  def make_book(line):
    try:
      title, writer, isbn, year = line.split('/')
      return Book(title, writer, isbn, year)
    except:
      raise ValueError('Bad Data')
