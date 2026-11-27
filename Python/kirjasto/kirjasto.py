import json
import os

FILENAME = "kirjat.json"

def load_books():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r", encoding="utf-8") as file:
            return json.load(file)
    return []

def save_books(books):
    with open(FILENAME, "w", encoding="utf-8") as file:
        json.dump(books, file, ensure_ascii=False, indent=4)

def main():
    books = load_books()

    while True:
        print("\n--- BOOK MANAGER (KIRJASTO) ---")
        print("1. Add a book")
        print("2. Remove a book")
        print("3. List all books")
        print("4. Search by author")
        print("0. Exit")

        choice = input("Select an action: ")

        if choice == "1":
            title = input("Book title: ")
            author = input("Author: ")
            books.append({"title": title, "author": author})
            save_books(books)
            print(f"Added '{title}' by {author}.")

        elif choice == "2":
            title = input("Enter the exact title of the book to remove: ")
            updated_books = [b for b in books if b["title"].lower() != title.lower()]
            if len(updated_books) < len(books):
                books = updated_books
                save_books(books)
                print(f"Removed '{title}'.")
            else:
                print("Book not found.")

        elif choice == "3":
            if not books:
                print("The library is empty.")
            else:
                print("\nBook Collection:")
                for i, b in enumerate(books, 1):
                    print(f"{i}. {b['title']} - {b['author']}")

        elif choice == "4":
            search = input("Enter author name to search: ").lower()
            matches = [b for b in books if search in b["author"].lower()]
            if not matches:
                print("No books found for that author.")
            else:
                print("\nMatching Books:")
                for b in matches:
                    print(f"- {b['title']} ({b['author']})")

        elif choice == "0":
            print("Exiting program.")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
