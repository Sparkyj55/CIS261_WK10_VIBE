#Heather Maynard
#CIS261
#WK10 VIBE Coding

 
DATA_FILE = "student_grades.txt"
ESC_KEY = "\x1b"


def calculate_average(test1, test2, test3):
    """Calculate the average of three test scores."""
    return (test1 + test2 + test3) / 3


def calculate_letter_grade(average):
    """Return the letter grade using the lower threshold for each grade range."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def validate_score(prompt):
    """Prompt until the user enters a numeric test score from 0 through 100."""
    while True:
        value = input(prompt).strip()
        if value == ESC_KEY:
            return None
        try:
            score = float(value)
            if 0 <= score <= 100:
                return score
            print("Error: score must be between 0 and 100.")
        except ValueError:
            print("Error: please enter a valid number.")


def create_student():
    """Collect and return a new student record dictionary."""
    name = input("Enter student name: ").strip()
    if name == ESC_KEY:
        return None
    if not name:
        print("Error: student name cannot be empty.")
        return None

    student_id = input("Enter student ID: ").strip()
    if student_id == ESC_KEY:
        return None
    if not student_id:
        print("Error: student ID cannot be empty.")
        return None

    test1 = validate_score("Enter Test 1 score: ")
    if test1 is None:
        return None
    test2 = validate_score("Enter Test 2 score: ")
    if test2 is None:
        return None
    test3 = validate_score("Enter Test 3 score: ")
    if test3 is None:
        return None

    average = calculate_average(test1, test2, test3)
    return {
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": calculate_letter_grade(average),
    }


def add_student(students):
    """Add one student and save the updated list to disk."""
    student = create_student()
    if student is None:
        print("Student entry canceled.")
        return

    students.append(student)
    if save_students(students):
        print(f"Student '{student['name']}' added successfully.")


def display_students(students):
    """Display all student records in a formatted table."""
    if not students:
        print("\nNo student records to display.")
        return

    print("\n{:<20} {:<12} {:>8} {:>8} {:>8} {:>10} {:>6}".format(
        "Name", "ID", "Test 1", "Test 2", "Test 3", "Average", "Grade"
    ))
    print("-" * 76)
    for student in students:
        print("{:<20} {:<12} {:>8.2f} {:>8.2f} {:>8.2f} {:>10.2f} {:>6}".format(
            student["name"][:20],
            student["id"][:12],
            student["test1"],
            student["test2"],
            student["test3"],
            student["average"],
            student["grade"],
        ))


def display_class_statistics(students):
    """Calculate and display averages, top/bottom names, and grade distribution."""
    if not students:
        print("\nNo student records available for statistics.")
        return

    averages = [student["average"] for student in students]
    highest = max(averages)
    lowest = min(averages)
    class_average = sum(averages) / len(averages)

    highest_students = [
        student["name"] for student in students
        if student["average"] == highest
    ]
    lowest_students = [
        student["name"] for student in students
        if student["average"] == lowest
    ]

    grade_distribution = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}
    for student in students:
        grade_distribution[student["grade"]] += 1

    print("\nClass Statistics")
    print(f"Highest average: {highest:.2f}")
    print(f"Highest scoring student(s): {', '.join(highest_students)}")
    print(f"Lowest average:  {lowest:.2f}")
    print(f"Lowest scoring student(s):  {', '.join(lowest_students)}")
    print(f"Class average:   {class_average:.2f}")
    print("Grade Distribution:")
    for grade in ("A", "B", "C", "D", "F"):
        print(f"{grade}: {grade_distribution[grade]}")


def search_student(students):
    """Search for students by name, ignoring letter case."""
    search_name = input("Enter student name to search: ").strip()
    if search_name == ESC_KEY:
        print("Search canceled.")
        return

    matches = [
        student for student in students
        if search_name.lower() in student["name"].lower()
    ]
    if not matches:
        print(f"No student matching '{search_name}' was found.")
        return

    display_students(matches)


def load_students():
    """Load pipe-delimited student records from DATA_FILE."""
    students = []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.rstrip("\n\r")
                if not line:
                    continue

                fields = line.split("|")
                if len(fields) != 7:
                    print(
                        f"Warning: skipped malformed record on line "
                        f"{line_number}."
                    )
                    continue

                name, student_id, test1, test2, test3, average, grade = fields
                try:
                    test1 = float(test1)
                    test2 = float(test2)
                    test3 = float(test3)
                    average = float(average)
                except ValueError:
                    print(
                        f"Warning: skipped invalid numeric record on line "
                        f"{line_number}."
                    )
                    continue

                students.append({
                    "name": name,
                    "id": student_id,
                    "test1": test1,
                    "test2": test2,
                    "test3": test3,
                    "average": average,
                    "grade": grade,
                })
    except FileNotFoundError:
        print(f"No existing data file found. A new '{DATA_FILE}' will be created.")
    except OSError as error:
        print(f"Error loading '{DATA_FILE}': {error}")

    return students


def save_students(students):
    """Save all student records to DATA_FILE using pipe-delimited format."""
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            for student in students:
                fields = [
                    student["name"],
                    student["id"],
                    f"{student['test1']:.2f}",
                    f"{student['test2']:.2f}",
                    f"{student['test3']:.2f}",
                    f"{student['average']:.2f}",
                    student["grade"],
                ]
                file.write("|".join(fields) + "\n")
        return True
    except OSError as error:
        print(f"Error saving '{DATA_FILE}': {error}")
        return False


def display_menu():
    """Display the program menu."""
    print("\nStudent Grade Calculator")
    print("1. Add a student")
    print("2. Display all students")
    print("3. Display class statistics")
    print("4. Search for a student")
    print("5. Exit")
    print("Press ESC or choose 5 to exit.")


def main():
    """Run the menu-driven student grade calculator."""
    students = load_students()

    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            display_class_statistics(students)
        elif choice == "4":
            search_student(students)
        elif choice in ("5", ESC_KEY):
            if save_students(students):
                print("Records saved. Goodbye!")
            else:
                print("Goodbye!")
            break
        else:
            print("Error: please enter a choice from 1 to 5 or press ESC.")


if __name__ == "__main__":
    main()
