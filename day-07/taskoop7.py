class Library:
    def __init__(self):
        self.__books = []  # private internal list

    def add_book(self, title):
        self.__books.append(title)
        print(f"Added: {title}")

    def remove_book(self, title):
        if title in self.__books:
            self.__books.remove(title)
            print(f"Removed: {title}")
        else:
            print(f"Book '{title}' not found.")

    def list_books(self):
        if not self.__books:
            print("Library is empty.")
        else:
            print("Books in library:")
            for i, book in enumerate(self.__books, 1):
                print(f"{i}. {book}")

# Test
lib = Library()
lib.add_book("Python Basics")
lib.add_book("Clean Code")
lib.add_book("Data Structures")

lib.remove_book("Clean Code")
lib.list_books()