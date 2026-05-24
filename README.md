[README.md](https://github.com/user-attachments/files/28192717/README.md)
# School Management System

A simple Flask-based school management system for managing students, teachers, classrooms, and principal records.

## Features

- **Student Management**: Add and view student records (name, age, grade)
- **Teacher Management**: Add and view teacher records (name, subject, phone)
- **Classroom Management**: Add and view classroom records (room number, capacity)
- **Principal Management**: Add and view principal records (name, email)
- **SQLite Database**: Uses SQLite for data storage
- **Responsive UI**: Built with Bootstrap for a modern, mobile-friendly interface

## Installation

1. Clone or download the project files
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. Navigate to the project directory
2. Run the Flask application:
   ```bash
   python app.py
   ```
3. Open your web browser and go to `http://127.0.0.1:5000`

## Usage

1. **Home Page**: Navigate to different management sections
2. **Add Records**: Use the forms on each page to add new records
3. **View Records**: All records are displayed in tables below the forms
4. **Navigation**: Use the "Back to Home" button to return to the main dashboard

## Database

The application automatically creates a SQLite database file (`school.db`) with the following tables:
- `students`: Stores student information
- `teachers`: Stores teacher information
- `classrooms`: Stores classroom information
- `principal`: Stores principal information

## Project Structure

```
seconde_edition/
├── app.py              # Main Flask application
├── templates/          # HTML templates
│   ├── index.html      # Home page
│   ├── students.html   # Student management
│   ├── teachers.html   # Teacher management
│   ├── classrooms.html # Classroom management
│   └── principal.html  # Principal management
├── requirements.txt    # Python dependencies
├── README.md          # This file
└── school.db          # SQLite database (created automatically)
```

## Technologies Used

- **Python 3**: Programming language
- **Flask**: Web framework
- **SQLite**: Database
- **Bootstrap 5**: CSS framework for UI
- **HTML5**: Markup language
