# Student Grade Analyzer Using Python

A beginner-friendly, menu-driven Python 3 command-line application developed for the **Codomax Digital Internship – Week 1**. It collects student details and subject-wise marks, validates input, computes academic metrics, assigns grades, identifies highest and lowest scores, and generates formatted academic performance reports for multiple students.

---

## Project Objective

Build a clean, modular Python application that automates student performance evaluation by:
- Taking student details (name and unique roll number) and marks for 5 subjects.
- Validating all inputs (non-empty strings, unique roll numbers, and marks between `0` and `100`).
- Calculating total marks, average marks, percentage, grade, and Pass/Fail status.
- Highlighting the highest and lowest scoring subjects (including ties).
- Generating structured individual performance reports and an overall class summary.

---

## Features

1. **Student Identity Input**: Accepts student name and unique roll number.
2. **5-Subject Marks Entry**: Evaluates `Mathematics`, `Science`, `English`, `Computer Science`, and `Social Studies`.
3. **Input Validation**: Rejects empty names/roll numbers, duplicate roll numbers, non-numeric marks, and out-of-range scores (`< 0` or `> 100`).
4. **Academic Calculations**: Computes total marks (out of 500), average marks, and overall percentage.
5. **Grading System**:
   | Percentage | Grade | Status |
   | :--- | :---: | :---: |
   | 90 – 100 | A+ | Pass |
   | 80 – 89 | A | Pass |
   | 70 – 79 | B | Pass |
   | 60 – 69 | C | Pass |
   | 40 – 59 | D | Pass |
   | Below 40 | Fail | Fail |
6. **Highest & Lowest Subject Detection**: Identifies top and bottom scoring subjects (handles ties cleanly).
7. **Formatted Academic Report**: Prints a clean report with all required metrics and constructive remarks.
8. **Multi-Student Support & Class Summary**: Stores multiple student records using Python lists and dictionaries, with options to review all reports or view class statistics.

---

## Project Folder Structure

```text
student-grade-analyzer-python/
├── .gitignore               # Ignores Python cache, virtual environments, and IDE files
├── LICENSE                  # MIT License
├── README.md                # Project documentation, usage guide, and sample I/O
├── requirements.txt         # Dependency declaration (Python standard library only)
├── analyzer.py              # Core calculation, grading, and report formatting functions
├── main.py                  # Interactive CLI menu, input validation, and main loop
└── tests/
    └── test_analyzer.py     # Automated unit tests using Python's unittest module
```

---

## How to Run the Project in VS Code

1. **Open the Project Folder**:
   - Launch **VS Code**.
   - Click **File > Open Folder...** and select `student-grade-analyzer-python`.
2. **Verify Python Interpreter**:
   - Press `Ctrl + Shift + P` (or `Cmd + Shift + P` on macOS), type **Python: Select Interpreter**, and choose your **Python 3** installation.
3. **Run the Application**:
   - Open `main.py` in the editor and click the **Run Python File** (`▶`) button in the top-right corner, **OR**
   - Open the integrated terminal in VS Code (`Ctrl + `` `) and run:
     ```bash
     python main.py
     ```
4. **Run Unit Tests**:
   - In the VS Code integrated terminal, run:
     ```bash
     python -m unittest discover -s tests -v
     ```

---

## Sample Input and Output

### Sample Input
```text
Select an option (1-4): 1

--- Enter Student Details ---
Enter Student Name: Aarav Sharma
Enter Roll Number: CDX101

Enter marks for 5 subjects (0 to 100):
Enter marks for Mathematics (0-100): 95
Enter marks for Science (0-100): 88
Enter marks for English (0-100): 82
Enter marks for Computer Science (0-100): 96
Enter marks for Social Studies (0-100): 79
```

### Sample Output
```text
==========================================================
              ACADEMIC PERFORMANCE REPORT
==========================================================
Student Name     : Aarav Sharma
Roll Number      : CDX101
----------------------------------------------------------
Subject-wise Marks:
  - Mathematics         :     95 / 100
  - Science             :     88 / 100
  - English             :     82 / 100
  - Computer Science    :     96 / 100
  - Social Studies      :     79 / 100
----------------------------------------------------------
Total Marks      : 440 / 500
Average Marks    : 88.00
Percentage       : 88.00%
Grade            : A
Result Status    : Pass
Highest Score    : Computer Science (96)
Lowest Score     : Social Studies (79)
----------------------------------------------------------
Remarks          : Very good performance! Consistent effort and strong understanding.
==========================================================
```

---

## Preparing & Pushing to GitHub

Run these commands inside the `student-grade-analyzer-python` folder to publish to GitHub:

```bash
git init
git add .
git commit -m "Initial commit: Student Grade Analyzer Using Python (Codomax Week 1)"
git branch -M main
git remote add origin https://github.com/<your-username>/student-grade-analyzer-python.git
git push -u origin main
```

---

## Author

Developed as part of **Codomax Digital Internship – Week 1**.
