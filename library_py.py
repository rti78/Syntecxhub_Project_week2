import json
import os

# ---------------------- Book Class ----------------------
class Book:
    def __init__(self, book_id, title, author, issued=False):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.issued = issued

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "issued": self.issued
        }

    @staticmethod
    def from_dict(data):
        return Book(data["book_id"], data["title"], data["author"], data["issued"])

# ---------------------- Library Class ----------------------
class Library:
    def __init__(self, file_name="library_data.json"):
        self.file_name = file_name
        self.books = {}    # HashMap-like dictionary
        self.load_data()   # Load from file on startup

    # Add a book
    def add_book(self, title, author):
        book_id = len(self.books) + 1
        new_book = Book(book_id, title, author)
        self.books[book_id] = new_book
        self.save_data()
        print(f"Book added successfully with ID: {book_id}")

    # Search by title or author (case insensitive)
    def search(self, keyword):
        keyword = keyword.lower()
        results = [
            book for book in self.books.values()
            if keyword in book.title.lower() or keyword in book.author.lower()
        ]
        return results

    # Issue book
    def issue_book(self, book_id):
        book = self.books.get(book_id)
        if not book:
            print("Invalid Book ID.")
            return
        if book.issued:
            print("Book already issued.")
            return
        book.issued = True
        self.save_data()
        print("Book issued successfully!")

    # Return book
    def return_book(self, book_id):
        book = self.books.get(book_id)
        if not book:
            print("Invalid Book ID.")
            return
        if not book.issued:
            print("Book is not issued.")
            return
        book.issued = False
        self.save_data()
        print("Book returned successfully!")

    # Reports
    def report(self):
        total = len(self.books)
        issued = sum(1 for b in self.books.values() if b.issued)

        print("\n====== Library Report ======")
        print(f"Total Books      : {total}")
        print(f"Issued Books     : {issued}")
        print(f"Available Books  : {total - issued}")
        print("============================\n")

    # Save to JSON file
    def save_data(self):
        data = {book_id: book.to_dict() for book_id, book in self.books.items()}
        with open(self.file_name, "w") as f:
            json.dump(data, f, indent=4)

    # Load from JSON file
    def load_data(self):
        if not os.path.exists(self.file_name):
            return
        with open(self.file_name, "r") as f:
            data = json.load(f)
            for book_id, book_data in data.items():
                self.books[int(book_id)] = Book.from_dict(book_data)

# ---------------------- User Menu ----------------------
def main():
    library = Library()

    while True:
        print("\n======= Library Menu =======")
        print("1. Add Book")
        print("2. Search Book")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Show Report")
        print("6. Exit")
        print("============================")

        choice = input("Enter your choice: ")

        if choice == "1":
            title = input("Enter title: ")
            author = input("Enter author: ")
            library.add_book(title, author)

        elif choice == "2":
            keyword = input("Enter title/author keyword: ")
            results = library.search(keyword)
            if results:
                print("\nSearch Results:")
                for book in results:
                    print(f"ID: {book.book_id} | {book.title} by {book.author} | Issued: {book.issued}")
            else:
                print("No book found.")

        elif choice == "3":
            book_id = int(input("Enter Book ID to issue: "))
            library.issue_book(book_id)

        elif choice == "4":
            book_id = int(input("Enter Book ID to return: "))
            library.return_book(book_id)

        elif choice == "5":
            library.report()

        elif choice == "6":
            print("Exiting...")
            break

        else:
            print("Invalid choice. Try again.")

# Run program
if __name__ == "__main__":
    main()

                 
