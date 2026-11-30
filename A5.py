
print("Student Marks Register")

students = {}

while True:
    print("\n1. Add Student")
    print("2. Display Student Marks")
    print("3. Calculate Average")
    print("4. Find Topper")
    print("5. Grade Distribution")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")

        marks = []
        for i in range(3):
            mark = float(input("Enter subject " + str(i + 1) + " marks: "))
            marks.append(mark)

        students[name] = marks
        print("Student details added successfully!")

    elif choice == "2":
        if len(students) == 0:
            print("No student records available.")
        else:
            for name, marks in students.items():
                print(name, ":", marks)

    elif choice == "3":
        if len(students) == 0:
            print("No student records available.")
        else:
            for name, marks in students.items():
                average = sum(marks) / len(marks)
                print(name, "Average:", round(average, 2))

    elif choice == "4":
        if len(students) == 0:
            print("No student records available.")
        else:
            topper = ""
            highest_average = -1

            for name, marks in students.items():
                average = sum(marks) / len(marks)

                if average > highest_average:
                    highest_average = average
                    topper = name

            print("Class Topper:", topper)
            print("Average Marks:", round(highest_average, 2))

    elif choice == "5":
        if len(students) == 0:
            print("No student records available.")
        else:
            grades = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}

            for marks in students.values():
                average = sum(marks) / len(marks)

                if average >= 90:
                    grades["A"] += 1
                elif average >= 75:
                    grades["B"] += 1
                elif average >= 60:
                    grades["C"] += 1
                elif average >= 40:
                    grades["D"] += 1
                else:
                    grades["F"] += 1

            print("\nGrade Distribution:")
            for grade, count in grades.items():
                print("Grade", grade, ":", count, "students")

    elif choice == "6":
        print("Thank you!")
        break

    else:
        print("Invalid choice! Please try again.")
