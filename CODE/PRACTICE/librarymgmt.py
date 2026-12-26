class Library():
    def __init__(self):
        self.book_name = []
    
    def add_book(self, book_name):
        self.book_name.append(book_name)
    
    def print_book(self):
        for book in self.book_name:
            print(book)
    
    def count_book(self):
        count = 0
        for book in self.book_name:
            count += 1
        print(f"Total number of books are: {count}")

book1 = Library()
book1.add_book('First Book')
book1.add_book('Third Book')
book1.print_book()
book1.count_book()


book2 = Library()
book2.add_book('Second Book')
book2.print_book()
book2.count_book()


