def get_number():
    while True:
        try:
            number = int(input("Enter a number: "))
            return number
        except ValueError:
            print("Invalid input! Please enter a valid number.")
def notes_app():
    while True:
        print("\n=== NOTES APP ===")
        print("1. Add Note")
        print("2. View Notes")
        print("3. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            note = input("Enter your note: ")
            try:
                with open("notes.txt", "a") as file:
                    file.write(note + "\n")
                print("Note saved successfully!")
            except OSError:
                print("Unable to save the note.")
        elif choice == "2":
            try:
                with open("notes.txt", "r") as file:
                    notes = file.read()
                if notes:
                    print("\nYour Notes:")
                    print(notes)
                else:
                    print("No notes available.")
            except FileNotFoundError:
                print("No notes found. Add a note first.")
            except OSError:
                print("Unable to read notes.")
        elif choice == "3":
            print("Thank you!")
            break
        else:
            print("Invalid choice! Please try again.")
print("=== SAFE INPUT VALIDATOR ===")
number = get_number()
print("You entered:", number)
notes_app()
