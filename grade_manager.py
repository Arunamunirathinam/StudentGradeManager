
# Student Grade Manager

# Store student details
students = []

# Function to calculate grade
def get_grade(mark):

    if mark >= 90:
        return "A"

    elif mark >= 80:
        return "B"

    elif mark >= 70:
        return "C"

    elif mark >= 60:
        return "D"

    else:
        return "E"


# Function to add a student
def add_student():

    name = input("Enter student name: ")

    while name.strip() == "":
        print("Name cannot be empty!")
        name = input("Enter student name: ")

    while True:
        try:
            mark = float(input("Enter student mark: "))

            if 0 <= mark <= 100:
                break
            else:
                print("Mark must be between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")

    student = {
        "name": name.strip(),
        "mark": mark,
        "grade": get_grade(mark)
    }

    students.append(student)

    print("Student added successfully!")


# Function to display student results
def show_results():

    if len(students) == 0:
        print("No students available!")
        return

    print("\n========== STUDENT RESULTS ==========")

    print(f"{'Name':<15}{'Mark':<10}{'Grade':<10}")
    print("-" * 35)

    marks = []

    for student in students:

        name = student["name"]
        mark = student["mark"]
        grade = student["grade"]

        print(f"{name:<15}{mark:<10.1f}{grade:<10}")

        marks.append(mark)

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print("-" * 35)
    print(f"Average: {average:.1f}")
    print(f"Highest: {highest}")
    print(f"Lowest: {lowest}")


# Main menu
while True:
    print("\n===== STUDENT GRADE MANAGER =====")
    print("1. Add Student")
    print("2. Show All Results")
    print("3. Quit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_student()

    elif choice == "2":
        show_results()

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please enter 1, 2, or 3.")