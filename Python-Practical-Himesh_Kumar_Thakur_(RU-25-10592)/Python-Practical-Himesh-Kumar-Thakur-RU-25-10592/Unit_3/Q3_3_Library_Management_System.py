# Name: Himesh Kumar Thakur
# Roll Number: RU-25-10592
# Unit: 3
# Question Number: 3.3

from datetime import date, timedelta

class Book:
    def __init__(self, isbn, title, author):
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True

    @staticmethod
    def valid_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)

class Member:
    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name
        self.borrowed = {}
        self.fine_balance = 0.0

class Library:
    default_loan_days = 14

    def __init__(self):
        self.books = {}
        self.members = {}
        self.transactions = []

    @classmethod
    def set_loan_days(cls, days):
        if days > 0:
            cls.default_loan_days = days

    def add_book(self, book):
        if not Book.valid_isbn(book.isbn):
            print("Invalid ISBN: use 10 or 13 digits.")
            return
        self.books[book.isbn] = book

    def issue(self, isbn, member_id):
        book, member = self.books.get(isbn), self.members.get(member_id)
        if not book or not member:
            print("Book or member not found.")
        elif not book.available:
            print("Book is currently unavailable.")
        elif len(member.borrowed) >= 3:
            print("Borrowing limit reached.")
        else:
            due = date.today() + timedelta(days=self.default_loan_days)
            book.available = False
            member.borrowed[isbn] = due
            self.transactions.append(f"Issued {isbn} to {member_id}")
            print("Book issued. Due date:", due)

    def return_book(self, isbn, member_id, returned_on=None):
        member, book = self.members.get(member_id), self.books.get(isbn)
        if not member or not book or isbn not in member.borrowed:
            print("This book is not borrowed by the member.")
            return
        returned_on = returned_on or date.today()
        due = member.borrowed.pop(isbn)
        late_days = max(0, (returned_on - due).days)
        fine = late_days * 5
        member.fine_balance += fine
        book.available = True
        self.transactions.append(f"Returned {isbn} by {member_id}; fine Rs.{fine}")
        print(f"Book returned. Late days: {late_days}; fine: Rs.{fine}")

    def search(self, query):
        matches = [b for b in self.books.values()
                   if query.lower() in b.title.lower() or query.lower() in b.author.lower()]
        for book in matches:
            print(book.title, "-", book.author, "|", "Available" if book.available else "Issued")
        if not matches:
            print("No matching books.")

library = Library()
library.add_book(Book("1234567890", "Python Basics", "A. Kumar"))
library.add_book(Book("1234567890123", "Learning Data Structures", "R. Sharma"))
library.members["M01"] = Member("M01", "Anshu")
library.members["M02"] = Member("M02", "Neha")

while True:
    print("\\n1 Search  2 Issue  3 Return  4 Add member  5 Transactions  0 Exit")
    choice = input("Choice: ").strip()
    if choice == "0":
        break
    elif choice == "1":
        library.search(input("Title or author: "))
    elif choice == "2":
        library.issue(input("ISBN: ").strip(), input("Member ID: ").strip())
    elif choice == "3":
        library.return_book(input("ISBN: ").strip(), input("Member ID: ").strip())
    elif choice == "4":
        mid = input("New member ID: ").strip()
        library.members[mid] = Member(mid, input("Member name: ").strip())
        print("Member added.")
    elif choice == "5":
        print("\\n".join(library.transactions) or "No transactions yet.")
    else:
        print("Invalid choice.")
