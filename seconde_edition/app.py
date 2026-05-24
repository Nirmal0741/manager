from flask import Flask, render_template, request, redirect
import sqlite3
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

# File upload configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'pdf', 'doc', 'docx'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Create upload folder if it doesn't exist
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def handle_file_upload(file):
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        # Add timestamp to avoid filename conflicts
        import time
        timestamp = str(int(time.time()))
        filename = f"{timestamp}_{filename}"
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)
        return file_path
    return None

# =========================
# DATABASE SETUP
# =========================

def get_db():
    conn = sqlite3.connect("school.db")
    conn.row_factory = sqlite3.Row
    return conn

def create_tables():
    conn = get_db()
    cursor = conn.cursor()

    # Create students table with new schema
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        registration_number TEXT UNIQUE,
        index_number TEXT UNIQUE,
        full_name TEXT,
        name_with_initials TEXT,
        gender TEXT,
        date_of_birth DATE,
        nic_passport TEXT,
        nationality TEXT,
        religion TEXT,
        address TEXT,
        contact_number TEXT,
        email TEXT,
        admission_date DATE,
        class_grade TEXT,
        status TEXT DEFAULT 'Active',
        student_photo TEXT,
        age INTEGER,
        grade TEXT
    )
    """)

    # Check if registration_number column exists, if not add it
    cursor.execute("PRAGMA table_info(students)")
    columns = [column[1] for column in cursor.fetchall()]
    
    if 'registration_number' not in columns:
        cursor.execute("ALTER TABLE students ADD COLUMN registration_number TEXT")
    
    if 'index_number' not in columns:
        cursor.execute("ALTER TABLE students ADD COLUMN index_number TEXT")
    
    if 'full_name' not in columns:
        cursor.execute("ALTER TABLE students ADD COLUMN full_name TEXT")
    
    if 'name_with_initials' not in columns:
        cursor.execute("ALTER TABLE students ADD COLUMN name_with_initials TEXT")
    
    if 'gender' not in columns:
        cursor.execute("ALTER TABLE students ADD COLUMN gender TEXT")
    
    if 'date_of_birth' not in columns:
        cursor.execute("ALTER TABLE students ADD COLUMN date_of_birth DATE")
    
    if 'nic_passport' not in columns:
        cursor.execute("ALTER TABLE students ADD COLUMN nic_passport TEXT")
    
    if 'nationality' not in columns:
        cursor.execute("ALTER TABLE students ADD COLUMN nationality TEXT")
    
    if 'religion' not in columns:
        cursor.execute("ALTER TABLE students ADD COLUMN religion TEXT")
    
    if 'address' not in columns:
        cursor.execute("ALTER TABLE students ADD COLUMN address TEXT")
    
    if 'contact_number' not in columns:
        cursor.execute("ALTER TABLE students ADD COLUMN contact_number TEXT")
    
    if 'parent_contact_number' not in columns:
        cursor.execute("ALTER TABLE students ADD COLUMN parent_contact_number TEXT")
    
    if 'contact' not in columns:
        cursor.execute("ALTER TABLE students ADD COLUMN contact TEXT")
    
    if 'status' not in columns:
        cursor.execute("ALTER TABLE students ADD COLUMN status TEXT DEFAULT 'Active'")
    
    if 'email' not in columns:
        cursor.execute("ALTER TABLE students ADD COLUMN email TEXT")
    
    if 'admission_date' not in columns:
        cursor.execute("ALTER TABLE students ADD COLUMN admission_date DATE")
    
    if 'class_grade' not in columns:
        cursor.execute("ALTER TABLE students ADD COLUMN class_grade TEXT")
    
    if 'student_photo' not in columns:
        cursor.execute("ALTER TABLE students ADD COLUMN student_photo TEXT")
    
    if 'leaving_certificate' not in columns:
        cursor.execute("ALTER TABLE students ADD COLUMN leaving_certificate TEXT")
    
    if 'birth_certificate' not in columns:
        cursor.execute("ALTER TABLE students ADD COLUMN birth_certificate TEXT")

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS teachers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        subject TEXT,
        phone TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS classrooms (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        room_number TEXT,
        capacity INTEGER
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS principal (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS parents (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_registration_number TEXT,
        father_name TEXT,
        father_phone TEXT,
        father_occupation TEXT,
        mother_name TEXT,
        mother_phone TEXT,
        mother_occupation TEXT,
        guardian_name TEXT,
        guardian_phone TEXT,
        guardian_occupation TEXT,
        guardian_relationship TEXT,
        address TEXT,
        email TEXT,
        FOREIGN KEY (student_registration_number) REFERENCES students(registration_number)
    )
    """)

    # Check if guardian columns exist in parents table, if not add them
    cursor.execute("PRAGMA table_info(parents)")
    parent_columns = [column[1] for column in cursor.fetchall()]
    
    if 'guardian_name' not in parent_columns:
        cursor.execute("ALTER TABLE parents ADD COLUMN guardian_name TEXT")
    
    if 'guardian_phone' not in parent_columns:
        cursor.execute("ALTER TABLE parents ADD COLUMN guardian_phone TEXT")
    
    if 'guardian_occupation' not in parent_columns:
        cursor.execute("ALTER TABLE parents ADD COLUMN guardian_occupation TEXT")
    
    if 'guardian_relationship' not in parent_columns:
        cursor.execute("ALTER TABLE parents ADD COLUMN guardian_relationship TEXT")

    conn.commit()
    conn.close()

create_tables()

# =========================
# ROUTES
# =========================

@app.route("/")
def index():
    conn = get_db()
    cursor = conn.cursor()
    
    # Get statistics
    cursor.execute("SELECT COUNT(*) FROM students")
    student_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM teachers")
    teacher_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM classrooms")
    classroom_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM principal")
    principal_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM parents")
    parent_count = cursor.fetchone()[0]
    
    # Get recent records
    cursor.execute("SELECT name, grade FROM students ORDER BY id DESC LIMIT 5")
    recent_students = cursor.fetchall()
    
    cursor.execute("SELECT name, subject FROM teachers ORDER BY id DESC LIMIT 5")
    recent_teachers = cursor.fetchall()
    
    conn.close()
    
    return render_template("index.html", 
                         student_count=student_count,
                         teacher_count=teacher_count,
                         classroom_count=classroom_count,
                         principal_count=principal_count,
                         parent_count=parent_count,
                         recent_students=recent_students,
                         recent_teachers=recent_teachers)

# -------------------------
# STUDENTS
# -------------------------

@app.route("/students", methods=["GET", "POST"])
def students():
    conn = get_db()
    cursor = conn.cursor()

    if request.method == "POST":
        # Check if this is an edit operation
        student_id = request.form.get("student_id")
        
        # Handle file uploads
        student_photo = None
        leaving_certificate = None
        birth_certificate = None
        
        if 'student_photo' in request.files and request.files['student_photo'].filename:
            student_photo = handle_file_upload(request.files['student_photo'])
        
        if 'leaving_certificate' in request.files and request.files['leaving_certificate'].filename:
            leaving_certificate = handle_file_upload(request.files['leaving_certificate'])
        
        if 'birth_certificate' in request.files and request.files['birth_certificate'].filename:
            birth_certificate = handle_file_upload(request.files['birth_certificate'])

        registration_number = request.form["registration_number"]
        index_number = request.form["index_number"]
        full_name = request.form["full_name"]
        name_with_initials = request.form["name_with_initials"]
        gender = request.form["gender"]
        date_of_birth = request.form["date_of_birth"]
        nic_passport = request.form["nic_passport"]
        nationality = request.form["nationality"]
        religion = request.form["religion"]
        address = request.form["address"]
        contact_number = request.form["contact_number"]
        parent_contact_number = request.form["parent_contact_number"]
        email = request.form["email"]
        admission_date = request.form["admission_date"]
        class_grade = request.form["class_grade"]
        status = request.form["status"]
        grade = request.form.get("grade", "")

        if student_id:
            # Update existing student
            update_fields = [
                "registration_number = ?", "index_number = ?", "full_name = ?", 
                "name_with_initials = ?", "gender = ?", "date_of_birth = ?",
                "nic_passport = ?", "nationality = ?", "religion = ?", "address = ?",
                "contact_number = ?", "parent_contact_number = ?", "email = ?",
                "admission_date = ?", "class_grade = ?", "status = ?", "grade = ?"
            ]
            update_values = [
                registration_number, index_number, full_name, name_with_initials, gender,
                date_of_birth, nic_passport, nationality, religion, address, contact_number,
                parent_contact_number, email, admission_date, class_grade, status, grade
            ]
            
            # Add file updates if provided
            if student_photo:
                update_fields.append("student_photo = ?")
                update_values.append(student_photo)
            
            if leaving_certificate:
                update_fields.append("leaving_certificate = ?")
                update_values.append(leaving_certificate)
            
            if birth_certificate:
                update_fields.append("birth_certificate = ?")
                update_values.append(birth_certificate)
            
            update_values.append(student_id)
            
            cursor.execute(f"""
                UPDATE students SET {', '.join(update_fields)}
                WHERE id = ?
            """, update_values)
        else:
            # Add new student
            cursor.execute("""
                INSERT INTO students (
                    registration_number, index_number, full_name, name_with_initials, gender,
                    date_of_birth, nic_passport, nationality, religion, address, contact_number,
                    parent_contact_number, email, admission_date, class_grade, status, grade,
                    student_photo, leaving_certificate, birth_certificate
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (registration_number, index_number, full_name, name_with_initials, gender,
                  date_of_birth, nic_passport, nationality, religion, address, contact_number,
                  parent_contact_number, email, admission_date, class_grade, status, grade,
                  student_photo, leaving_certificate, birth_certificate))
        conn.commit()

    # Handle search
    search_query = request.args.get("search", "")
    if search_query:
        cursor.execute("""
            SELECT * FROM students 
            WHERE full_name LIKE ? OR registration_number LIKE ? OR index_number LIKE ? OR grade LIKE ? OR class_grade LIKE ?
            ORDER BY registration_number
        """, (f"%{search_query}%", f"%{search_query}%", f"%{search_query}%", f"%{search_query}%", f"%{search_query}%"))
    else:
        cursor.execute("SELECT * FROM students ORDER BY registration_number")
    
    data = cursor.fetchall()
    conn.close()

    return render_template("students.html", students=data, search_query=search_query)

@app.route("/get_student/<int:student_id>")
def get_student(student_id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
    student = cursor.fetchone()
    conn.close()
    
    if student:
        return dict(student)
    return {"error": "Student not found"}, 404

@app.route("/delete_student/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    conn.close()
    return {"success": True}

@app.route("/student_details/<int:student_id>")
def student_details(student_id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
    student = cursor.fetchone()
    conn.close()
    
    if student:
        return render_template("student_details.html", student=student)
    else:
        return "Student not found", 404

# -------------------------
# TEACHERS
# -------------------------

@app.route("/teachers", methods=["GET", "POST"])
def teachers():
    conn = get_db()
    cursor = conn.cursor()

    if request.method == "POST":
        name = request.form["name"]
        subject = request.form["subject"]
        phone = request.form["phone"]

        cursor.execute("INSERT INTO teachers (name, subject, phone) VALUES (?, ?, ?)",
                       (name, subject, phone))
        conn.commit()

    cursor.execute("SELECT * FROM teachers")
    data = cursor.fetchall()
    conn.close()

    return render_template("teachers.html", teachers=data)

# -------------------------
# CLASSROOMS
# -------------------------

@app.route("/classrooms", methods=["GET", "POST"])
def classrooms():
    conn = get_db()
    cursor = conn.cursor()

    if request.method == "POST":
        room_number = request.form["room_number"]
        capacity = request.form["capacity"]

        cursor.execute("INSERT INTO classrooms (room_number, capacity) VALUES (?, ?)",
                       (room_number, capacity))
        conn.commit()

    cursor.execute("SELECT * FROM classrooms")
    data = cursor.fetchall()
    conn.close()

    return render_template("classrooms.html", classrooms=data)

# -------------------------
# PRINCIPAL
# -------------------------

@app.route("/principal", methods=["GET", "POST"])
def principal():
    conn = get_db()
    cursor = conn.cursor()

    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]

        cursor.execute("INSERT INTO principal (name, email) VALUES (?, ?)",
                       (name, email))
        conn.commit()

    cursor.execute("SELECT * FROM principal")
    data = cursor.fetchall()
    conn.close()

    return render_template("principal.html", principal=data)

# -------------------------
# PARENTS
# -------------------------

@app.route("/parents", methods=["GET", "POST"])
def parents():
    conn = get_db()
    cursor = conn.cursor()

    if request.method == "POST":
        # Check if this is an edit operation
        parent_id = request.form.get("parent_id")
        
        student_registration_number = request.form["student_registration_number"]
        father_name = request.form["father_name"]
        father_phone = request.form["father_phone"]
        father_occupation = request.form["father_occupation"]
        mother_name = request.form["mother_name"]
        mother_phone = request.form["mother_phone"]
        mother_occupation = request.form["mother_occupation"]
        guardian_name = request.form.get("guardian_name", "")
        guardian_phone = request.form.get("guardian_phone", "")
        guardian_occupation = request.form.get("guardian_occupation", "")
        guardian_relationship = request.form.get("guardian_relationship", "")
        address = request.form["address"]
        email = request.form["email"]

        if parent_id:
            # Update existing parent
            cursor.execute("""
                UPDATE parents SET 
                    student_registration_number = ?, father_name = ?, father_phone = ?, father_occupation = ?,
                    mother_name = ?, mother_phone = ?, mother_occupation = ?, guardian_name = ?,
                    guardian_phone = ?, guardian_occupation = ?, guardian_relationship = ?,
                    address = ?, email = ?
                WHERE id = ?
            """, (student_registration_number, father_name, father_phone, father_occupation,
                  mother_name, mother_phone, mother_occupation, guardian_name, guardian_phone,
                  guardian_occupation, guardian_relationship, address, email, parent_id))
        else:
            # Add new parent
            cursor.execute("""
                INSERT INTO parents (
                    student_registration_number, father_name, father_phone, father_occupation,
                    mother_name, mother_phone, mother_occupation, guardian_name, guardian_phone,
                    guardian_occupation, guardian_relationship, address, email
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (student_registration_number, father_name, father_phone, father_occupation,
                  mother_name, mother_phone, mother_occupation, guardian_name, guardian_phone,
                  guardian_occupation, guardian_relationship, address, email))
        conn.commit()

    # Get all parents with student information
    search_query = request.args.get("search", "")
    if search_query:
        cursor.execute("""
            SELECT p.*, s.name as student_name, s.grade as student_grade, s.index_number
            FROM parents p
            LEFT JOIN students s ON p.student_registration_number = s.registration_number
            WHERE s.registration_number LIKE ? OR s.index_number LIKE ? OR s.name LIKE ? OR 
                  p.father_name LIKE ? OR p.mother_name LIKE ? OR p.guardian_name LIKE ?
            ORDER BY p.id DESC
        """, (f"%{search_query}%", f"%{search_query}%", f"%{search_query}%", 
              f"%{search_query}%", f"%{search_query}%", f"%{search_query}%"))
    else:
        cursor.execute("""
            SELECT p.*, s.name as student_name, s.grade as student_grade, s.index_number
            FROM parents p
            LEFT JOIN students s ON p.student_registration_number = s.registration_number
            ORDER BY p.id DESC
        """)
    data = cursor.fetchall()

    # Get all students for dropdown
    cursor.execute("SELECT registration_number, name, grade FROM students ORDER BY registration_number")
    students = cursor.fetchall()

    conn.close()

    return render_template("parents.html", parents=data, students=students)

@app.route("/get_parent/<int:parent_id>")
def get_parent(parent_id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM parents WHERE id = ?", (parent_id,))
    parent = cursor.fetchone()
    conn.close()
    
    if parent:
        return dict(parent)
    return {"error": "Parent not found"}, 404

# =========================

if __name__ == "__main__":
    app.run(debug=True)
