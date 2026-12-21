"""
Unit tests for the Student Grade Analyzer application.
Run with: python -m unittest discover -s tests
"""

import unittest
from io import StringIO
from unittest.mock import patch

from analyzer import (
    SUBJECTS,
    analyze_student,
    assign_grade,
    build_class_summary,
    calculate_average,
    calculate_percentage,
    calculate_total,
    determine_status,
    find_highest_and_lowest,
    format_student_report,
)
import main as app_main


class TestAnalyzerCalculations(unittest.TestCase):
    def test_grade_boundaries(self):
        self.assertEqual(assign_grade(100), "A+")
        self.assertEqual(assign_grade(90), "A+")
        self.assertEqual(assign_grade(89.99), "A")
        self.assertEqual(assign_grade(80), "A")
        self.assertEqual(assign_grade(79), "B")
        self.assertEqual(assign_grade(70), "B")
        self.assertEqual(assign_grade(69), "C")
        self.assertEqual(assign_grade(60), "C")
        self.assertEqual(assign_grade(59), "D")
        self.assertEqual(assign_grade(40), "D")
        self.assertEqual(assign_grade(39.9), "Fail")
        self.assertEqual(assign_grade(0), "Fail")

    def test_determine_status(self):
        self.assertEqual(determine_status(40), "Pass")
        self.assertEqual(determine_status(85.5), "Pass")
        self.assertEqual(determine_status(39.5), "Fail")
        self.assertEqual(determine_status(0), "Fail")

    def test_totals_average_and_percentage(self):
        marks = {
            "Mathematics": 95,
            "Science": 88,
            "English": 82,
            "Computer Science": 96,
            "Social Studies": 79,
        }
        total = calculate_total(marks)
        avg = calculate_average(total, len(marks))
        pct = calculate_percentage(total, 500)

        self.assertEqual(total, 440)
        self.assertEqual(avg, 88.0)
        self.assertEqual(pct, 88.0)

    def test_find_highest_and_lowest_with_tie(self):
        marks = {
            "Mathematics": 90,
            "Science": 90,
            "English": 75,
            "Computer Science": 60,
            "Social Studies": 60,
        }
        (high_subjs, high_val), (low_subjs, low_val) = find_highest_and_lowest(marks)
        self.assertEqual(high_val, 90)
        self.assertEqual(high_subjs, ["Mathematics", "Science"])
        self.assertEqual(low_val, 60)
        self.assertEqual(low_subjs, ["Computer Science", "Social Studies"])

    def test_analyze_student_and_report_format(self):
        marks = {
            "Mathematics": 92,
            "Science": 91,
            "English": 89,
            "Computer Science": 98,
            "Social Studies": 90,
        }
        record = analyze_student("Aarav Sharma", "CDX101", marks)
        self.assertEqual(record["total_marks"], 460)
        self.assertEqual(record["average"], 92.0)
        self.assertEqual(record["percentage"], 92.0)
        self.assertEqual(record["grade"], "A+")
        self.assertEqual(record["status"], "Pass")

        report = format_student_report(record)
        self.assertIn("Aarav Sharma", report)
        self.assertIn("CDX101", report)
        self.assertIn("460 / 500", report)
        self.assertIn("92.00%", report)
        self.assertIn("Computer Science (98)", report)
        self.assertIn("English (89)", report)

    def test_build_class_summary(self):
        s1 = analyze_student(
            "Riya",
            "101",
            {sub: 85 for sub in SUBJECTS},
        )
        s2 = analyze_student(
            "Kabir",
            "102",
            {sub: 30 for sub in SUBJECTS},
        )
        summary = build_class_summary([s1, s2])
        self.assertIn("Total Students   : 2", summary)
        self.assertIn("Passed           : 1", summary)
        self.assertIn("Failed           : 1", summary)
        self.assertIn("Class Average    : 57.50%", summary)
        self.assertIn("Riya (Roll No: 101, 85.00%)", summary)


class TestInputValidation(unittest.TestCase):
    def test_get_valid_mark_rejects_invalid_and_accepts_valid(self):
        inputs = ["abc", "-5", "105", "88.5"]
        with patch("builtins.input", side_effect=inputs), patch("sys.stdout", new=StringIO()) as fake_out:
            mark = app_main.get_valid_mark("Mathematics")
        self.assertEqual(mark, 88.5)
        output = fake_out.getvalue()
        self.assertIn("Invalid input!", output)
        self.assertIn("Invalid range!", output)

    def test_get_unique_roll_number_rejects_duplicate(self):
        existing = [{"roll_number": "CDX101"}]
        inputs = ["cdx101", "CDX102"]
        with patch("builtins.input", side_effect=inputs), patch("sys.stdout", new=StringIO()) as fake_out:
            roll = app_main.get_unique_roll_number(existing)
        self.assertEqual(roll, "CDX102")
        self.assertIn("already exists", fake_out.getvalue())


if __name__ == "__main__":
    unittest.main()
