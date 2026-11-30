
print("To-Do List and Unique Word Finder")

tasks = []

while True:
    print("\n1. Add Task")
    print("2. Remove Task")
    print("3. Mark Task as Done")
    print("4. View Tasks")
    print("5. Find Unique Words")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter a task: ")
        tasks.append({"name": task, "done": False})
        print("Task added successfully")

    elif choice == "2":
        task = input("Enter the task to remove: ")

        found = False
        for item in tasks:
            if item["name"] == task:
                tasks.remove(item)
                found = True
                print("Task removed successfully")
                break

        if not found:
            print("Task not found")

    elif choice == "3":
        task = input("Enter the task to mark as done: ")

        found = False
        for item in tasks:
            if item["name"] == task:
                item["done"] = True
                found = True
                print("Task marked as done")
                break

        if not found:
            print("Task not found")

    elif choice == "4":
        print("\nYour To-Do List:")

        if len(tasks) == 0:
            print("No tasks available.")
        else:
            for item in tasks:
                if item["done"]:
                    print("[Done]", item["name"])
                else:
                    print("[Pending]", item["name"])

    elif choice == "5":
        text = input("Enter a sentence: ")
        words = text.lower().split()
        unique_words = set(words)

        print("Unique words:", unique_words)
        print("Total unique words:", len(unique_words))

        break

    else:
        print("Invalid choice! Please try again")
