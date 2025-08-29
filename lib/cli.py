from helpers import (
    initialize,
    create_record,
    print_records,
    search_database,
    update_record,
    delete_record,
    exit_program
)

def menu():
    print("\n--- Sports Locker CLI ---")
    print("1. Search the database")
    print("2. Print all records")
    print("3. Create new record")
    print("4. Update existing record")
    print("5. Delete record")
    print("0. Exit")

def main():
    initialize() 
    while True:
        menu()
        choice = input("> ")

        if choice == "1":
            search_database()
        elif choice == "2":
            print_records()
        elif choice == "3":
            create_record()
        elif choice == "4":
            update_record()
        elif choice == "5":
            delete_record()
        elif choice == "0":
            exit_program()
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
