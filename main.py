"""
main.py - Command-Line Interface for Student Grade Analyzer Using Python
Project: Student Grade Analyzer Using Python (Codomax Digital Internship - Week 1)

Handles user interaction, input validation, storing multiple student records
in a list of dictionaries, and displaying academic reports and class summaries.
"""

from analyzer import (
    MAX_MARKS_PER_SUBJECT,
    SUBJECTS,
    analyze_student,
    build_class_summary,
    format_student_report,
)


def get_non_empty_input(prompt_text):
    """Prompt the user until a non-empty string is entered."""
    while True:
        value = input(prompt_text).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def get_unique_roll_number(existing_students):
    """
    Prompt for a non-empty roll number and ensure it does not duplicate
    an already entered student's roll number.
    """
    existing_rolls = {student["roll_number"].lower() for student in existing_students}
    while True:
        roll_number = get_non_empty_input("Enter Roll Number: ")
        if roll_number.lower() in existing_rolls:
            print(f"Roll Number '{roll_number}' already exists. Please enter a unique roll number.")
        else:
            return roll_number


def get_valid_mark(subject_name):
    """
    Prompt for a subject's marks and validate that the input is a number
    between 0 and 100 (inclusive).
    """
    while True:
        raw_input = input(f"Enter marks for {subject_name} (0-{MAX_MARKS_PER_SUBJECT}): ").strip()
        try:
            score = float(raw_input)
        except ValueError:
            print("Invalid input! Please enter a numeric value (e.g., 85 or 85.5).")
            continue

        if 0 <= score <= MAX_MARKS_PER_SUBJECT:
            return score
        else:
            print(f"Invalid range! Marks must be between 0 and {MAX_MARKS_PER_SUBJECT}.")


def collect_student_data(existing_students):
    """Collect a student's details and marks for all 5 subjects, then analyze them."""
    print("\n--- Enter Student Details ---")
    name = get_non_empty_input("Enter Student Name: ")
    roll_number = get_unique_roll_number(existing_students)

    print(f"\nEnter marks for {len(SUBJECTS)} subjects (0 to {MAX_MARKS_PER_SUBJECT}):")
    marks = {}
    for subject in SUBJECTS:
        marks[subject] = get_valid_mark(subject)

    return analyze_student(name, roll_number, marks)


def ask_yes_no(prompt_text):
    """Ask a yes/no question and validate the response."""
    while True:
        choice = input(prompt_text).strip().lower()
        if choice in ("y", "yes"):
            return True
        if choice in ("n", "no"):
            return False
        print("Please enter 'y' (yes) or 'n' (no).")


def display_menu():
    """Print the main application menu."""
    print("\n" + "=" * 58)
    print("         STUDENT GRADE ANALYZER USING PYTHON")
    print("=" * 58)
    print("1. Add Student(s) & Generate Report")
    print("2. View All Student Reports")
    print("3. View Class Summary")
    print("4. Exit")
    print("=" * 58)


def main():
    """Main entry point of the Student Grade Analyzer application."""
    # List to store analyzed student dictionaries
    students = []

    print("Welcome to the Student Grade Analyzer!")

    while True:
        display_menu()
        choice = input("Select an option (1-4): ").strip()

        if choice == "1":
            while True:
                student_record = collect_student_data(students)
                students.append(student_record)

                print("\n" + format_student_report(student_record))

                if not ask_yes_no("\nDo you want to enter another student? (y/n): "):
                    break

        elif choice == "2":
            if not students:
                print("\nNo student records found. Please add a student first (Option 1).")
            else:
                print(f"\nDisplaying {len(students)} student report(s):")
                for record in students:
                    print("\n" + format_student_report(record))

        elif choice == "3":
            print("\n" + build_class_summary(students))

        elif choice == "4":
            if students:
                print("\nFinal Class Overview:")
                print(build_class_summary(students))
            print("\nThank you for using Student Grade Analyzer. Goodbye!")
            break

        else:
            print("Invalid menu choice. Please enter a number from 1 to 4.")


if __name__ == "__main__":
    main()
