
# main.py

from models import Book, Magazine, DVD, Member, LibraryItem


def main():

    # Creating library items
    book = Book("Python 101", 1, "A. Rao")
    magazine = Magazine("Science Today", 2, 48)
    dvd = DVD("Planet Earth", 3, 90)

    # Creating members
    alice = Member("Alice", 101)
    bob = Member("Bob", 102, max_items=1)

    print("===== CAMPUS LIBRARY MANAGER =====")

    # 1. Borrowing a book
    try:
        alice.borrow(book)
        print("Alice borrowed:", book.describe())

        # Bob tries to borrow the same book
        bob.borrow(book)

    except ValueError as e:
        print("Could not borrow:", e)

    # 2. Borrowing limit demonstration
    try:
        bob.borrow(magazine)
        print("Bob borrowed:", magazine.describe())

        bob.borrow(dvd)

    except ValueError as e:
        print("Could not borrow:", e)

    # 3. Returning an item not borrowed
    try:
        bob.return_item(book)

    except ValueError as e:
        print("Could not return:", e)

    # 4. Returning a book with a late fee
    try:
        fee = alice.return_item(book, days_late=3)

        print("Alice returned the book.")
        print("Late fee: Rs", fee)

    except ValueError as e:
        print("Could not return:", e)

    # 5. Polymorphism demonstration
    print("\n===== LATE FEE DETAILS =====")

    items = [book, magazine, dvd]

    for item in items:
        print(
            item.describe(),
            "-> Late fee for 3 days: Rs",
            item.late_fee(3)
        )

    # 6. Encapsulation demonstration
    print("\n===== AVAILABILITY CHECK =====")

    print("Book available:", book.is_available())

    try:
        print(book.__available)

    except AttributeError:
        print("Direct access to private availability is not allowed.")

    # 7. Borrowed item list
    print("\nAlice's borrowed items:", alice.borrowed_titles())

    # 8. Total item count
    print("\nTotal items created:", LibraryItem.total_items)


if __name__ == "__main__":
    main()
