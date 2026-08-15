# Student Management System

A console-based student management system developed with Python and Object-Oriented Programming principles.

## Features

- Add new students
- List all students
- Search for students by student ID
- Delete students
- Update student information
- Add and remove courses
- Update course grades
- Calculate student grade averages
- Validate user input
- Save and load student data using JSON

## Technologies

- Python
- Object-Oriented Programming (OOP)
- JSON
- File I/O
- Exception Handling
- Input Validation

## Project Structure

```text
student-management-system/
│
├── main.py
├── student.py
├── manager.py
├── data.json
└── README.md
```

### File Descriptions

- `main.py` — Handles the user interface and program flow.
- `student.py` — Contains the `Student` class and student-related operations.
- `manager.py` — Contains the `StudentManager` class and manages student records and JSON data.
- `data.json` — Stores student and course data.
- `README.md` — Contains information about the project.

## How to Run

1. Clone the repository.
2. Make sure Python is installed on your computer.
3. Open the project folder in your terminal.
4. Run the following command:

```bash
python main.py
```

## Usage

When the program starts, a menu is displayed:

```text
===== Student Management System =====

1. Add Student
2. List Students
3. Search Student
4. Delete Student
5. Update Student Information
6. Add Course
7. Remove Course
8. Update Course Grade
9. Calculate Student Average
10. Save Data
11. Exit
```

Select an option from the menu and follow the instructions displayed in the terminal.

Student and course data can be saved to `data.json` and loaded automatically when the program starts.

## Future Improvements

- Add a graphical user interface (GUI)
- Add database support
- Improve input validation
- Add more advanced reporting features