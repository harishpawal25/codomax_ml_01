"""
analyzer.py - Core Academic Performance & Grade Analysis Module
Project: Student Grade Analyzer Using Python (Codomax Digital Internship - Week 1)

This module contains pure, reusable functions to calculate totals, averages,
percentages, grades, pass/fail status, highest/lowest subject scores, and
formatted academic reports for students.
"""

# Fixed list of 5 subjects evaluated for every student
SUBJECTS = [
    "Mathematics",
    "Science",
    "English",
    "Computer Science",
    "Social Studies",
]

MAX_MARKS_PER_SUBJECT = 100
TOTAL_MAX_MARKS = len(SUBJECTS) * MAX_MARKS_PER_SUBJECT


def calculate_total(marks):
    """Return the sum of marks across all subjects."""
    total = 0.0
    for score in marks.values():
        total += score
    return round(total, 2)


def calculate_average(total_marks, subject_count):
    """Return the average marks per subject."""
    if subject_count <= 0:
        return 0.0
    return round(total_marks / subject_count, 2)


def calculate_percentage(total_marks, max_total_marks=TOTAL_MAX_MARKS):
    """Return the overall percentage out of max_total_marks."""
    if max_total_marks <= 0:
        return 0.0
    return round((total_marks / max_total_marks) * 100, 2)


def assign_grade(percentage):
    """
    Assign a letter grade based on the percentage score:
      - 90 to 100 : A+
      - 80 to 89  : A
      - 70 to 79  : B
      - 60 to 69  : C
      - 40 to 59  : D
      - Below 40  : Fail
    """
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "Fail"


def determine_status(percentage):
    """Return 'Pass' if percentage is 40 or above, otherwise 'Fail'."""
    if percentage >= 40:
        return "Pass"
    return "Fail"


def get_performance_remarks(grade):
    """Return constructive performance remarks tailored to the student's grade."""
    remarks_map = {
        "A+": "Outstanding performance! Keep up the exceptional dedication.",
        "A": "Very good performance! Consistent effort and strong understanding.",
        "B": "Good performance! With a little more focus, you can reach the top tier.",
        "C": "Satisfactory performance. Spend extra time revising weaker topics.",
        "D": "Needs improvement. Regular practice and structured study are recommended.",
        "Fail": "Needs serious improvement. Seek guidance and focus on fundamentals.",
    }
    return remarks_map.get(grade, "Performance recorded.")


def find_highest_and_lowest(marks):
    """
    Identify the highest and lowest scoring subjects from a marks dictionary.

    Returns a tuple:
      ((highest_subjects_list, highest_score), (lowest_subjects_list, lowest_score))
    Using lists handles ties cleanly when two subjects share the same top or bottom score.
    """
    if not marks:
        return (([], 0.0), ([], 0.0))

    scores = list(marks.values())
    highest_score = max(scores)
    lowest_score = min(scores)

    highest_subjects = [
        subject for subject, score in marks.items() if score == highest_score
    ]
    lowest_subjects = [
        subject for subject, score in marks.items() if score == lowest_score
    ]

    return (highest_subjects, highest_score), (lowest_subjects, lowest_score)


def format_score(score):
    """Format whole numbers cleanly (e.g., 90 instead of 90.0) while keeping decimals."""
    if float(score).is_integer():
        return str(int(score))
    return f"{score:.2f}"


def analyze_student(name, roll_number, marks):
    """
    Analyze a single student's marks and return a structured dictionary
    containing all calculated academic metrics.
    """
    subject_count = len(marks)
    max_total = subject_count * MAX_MARKS_PER_SUBJECT

    total_marks = calculate_total(marks)
    average_marks = calculate_average(total_marks, subject_count)
    percentage = calculate_percentage(total_marks, max_total)
    grade = assign_grade(percentage)
    status = determine_status(percentage)
    remarks = get_performance_remarks(grade)
    highest_info, lowest_info = find_highest_and_lowest(marks)

    return {
        "name": name,
        "roll_number": roll_number,
        "marks": dict(marks),
        "total_marks": total_marks,
        "max_total": max_total,
        "average": average_marks,
        "percentage": percentage,
        "grade": grade,
        "status": status,
        "remarks": remarks,
        "highest": highest_info,
        "lowest": lowest_info,
    }


def format_student_report(student_record):
    """Build and return a formatted, readable academic performance report string."""
    highest_subjects, highest_score = student_record["highest"]
    lowest_subjects, lowest_score = student_record["lowest"]

    highest_label = ", ".join(highest_subjects)
    lowest_label = ", ".join(lowest_subjects)

    border = "=" * 58
    divider = "-" * 58

    lines = [
        border,
        "              ACADEMIC PERFORMANCE REPORT",
        border,
        f"Student Name     : {student_record['name']}",
        f"Roll Number      : {student_record['roll_number']}",
        divider,
        "Subject-wise Marks:",
    ]

    for subject, score in student_record["marks"].items():
        lines.append(f"  - {subject:<20}: {format_score(score):>6} / {MAX_MARKS_PER_SUBJECT}")

    lines.extend([
        divider,
        f"Total Marks      : {format_score(student_record['total_marks'])} / {student_record['max_total']}",
        f"Average Marks    : {student_record['average']:.2f}",
        f"Percentage       : {student_record['percentage']:.2f}%",
        f"Grade            : {student_record['grade']}",
        f"Result Status    : {student_record['status']}",
        f"Highest Score    : {highest_label} ({format_score(highest_score)})",
        f"Lowest Score     : {lowest_label} ({format_score(lowest_score)})",
        divider,
        f"Remarks          : {student_record['remarks']}",
        border,
    ])

    return "\n".join(lines)


def build_class_summary(students):
    """
    Generate a summary string across all entered students, showing total count,
    pass/fail counts, class average percentage, and top scorer(s).
    """
    if not students:
        return "No student records available yet."

    total_students = len(students)
    passed_count = sum(1 for s in students if s["status"] == "Pass")
    failed_count = total_students - passed_count
    class_avg_pct = round(
        sum(s["percentage"] for s in students) / total_students, 2
    )

    top_percentage = max(s["percentage"] for s in students)
    toppers = [
        f"{s['name']} (Roll No: {s['roll_number']}, {s['percentage']:.2f}%)"
        for s in students
        if s["percentage"] == top_percentage
    ]

    border = "=" * 58
    lines = [
        border,
        "                 CLASS PERFORMANCE SUMMARY",
        border,
        f"Total Students   : {total_students}",
        f"Passed           : {passed_count}",
        f"Failed           : {failed_count}",
        f"Class Average    : {class_avg_pct:.2f}%",
        f"Top Performer(s) : {'; '.join(toppers)}",
        border,
    ]
    return "\n".join(lines)
