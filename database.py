import sqlite3

# 🔹 Connect to database
def connect_db():
    return sqlite3.connect("students.db")

# 🔹 Create table
def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT,
        marks INTEGER,
        attendance INTEGER
    )
    """)

    conn.commit()
    conn.close()

# 🔹 Add student
def add_student(name, email, marks, attendance):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO students (name, email, marks, attendance) VALUES (?, ?, ?, ?)",
        (name, email, marks, attendance)
    )

    conn.commit()
    conn.close()

# 🔹 View students
def view_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()

    print("\n--- STUDENT LIST ---")
    for row in rows:
        print(f"ID: {row[0]} | Name: {row[1]} | Marks: {row[3]} | Attendance: {row[4]}")

    conn.close()

# 🔹 Delete student
def delete_student(student_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()
    conn.close()

# 🔥 Insert default data (FORCE RESET EVERY TIME)
def insert_default_data():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.executescript("""
    DELETE FROM students;

    INSERT INTO students (name, email, marks, attendance) VALUES
    ('Aarav Sharma','aarav@gmail.com',78,85),
    ('Vivaan Patel','vivaan@gmail.com',82,88),
    ('Aditya Singh','aditya@gmail.com',91,92),
    ('Vihaan Gupta','vihaan@gmail.com',67,75),
    ('Arjun Mehta','arjun@gmail.com',74,80),
    ('Sai Kumar','sai@gmail.com',88,90),
    ('Reyansh Jain','reyansh@gmail.com',59,65),
    ('Krishna Verma','krishna@gmail.com',95,98),
    ('Ishaan Roy','ishaan@gmail.com',72,78),
    ('Rohan Das','rohan@gmail.com',64,70),

    ('Ananya Sharma','ananya@gmail.com',85,89),
    ('Diya Patel','diya@gmail.com',77,83),
    ('Saanvi Singh','saanvi@gmail.com',92,96),
    ('Myra Gupta','myra@gmail.com',68,74),
    ('Aadhya Mehta','aadhya@gmail.com',73,79),
    ('Kiara Jain','kiara@gmail.com',89,91),
    ('Ira Verma','ira@gmail.com',58,64),
    ('Navya Roy','navya@gmail.com',94,97),
    ('Sara Das','sara@gmail.com',71,76),
    ('Riya Kapoor','riya@gmail.com',66,72),

    ('Kabir Khan','kabir@gmail.com',79,84),
    ('Aryan Mishra','aryan@gmail.com',81,87),
    ('Yash Gupta','yash@gmail.com',76,82),
    ('Manav Joshi','manav@gmail.com',69,74),
    ('Dev Malhotra','dev@gmail.com',88,93),
    ('Kunal Shah','kunal@gmail.com',63,67),
    ('Harsh Agarwal','harsh@gmail.com',72,78),
    ('Nikhil Bansal','nikhil@gmail.com',85,89),
    ('Siddharth Jain','sid@gmail.com',90,94),
    ('Tanishq Verma','tanishq@gmail.com',58,62),

    ('Aisha Khan','aisha@gmail.com',87,91),
    ('Zara Sheikh','zara@gmail.com',75,80),
    ('Meher Kapoor','meher@gmail.com',82,86),
    ('Fatima Ansari','fatima@gmail.com',68,73),
    ('Noor Ali','noor@gmail.com',91,95),
    ('Hina Siddiqui','hina@gmail.com',64,69),
    ('Alisha Khan','alisha@gmail.com',78,83),
    ('Saba Mirza','saba@gmail.com',72,77),
    ('Iqra Shaikh','iqra@gmail.com',88,92),
    ('Afreen Khan','afreen@gmail.com',59,65);
    """)

    conn.commit()
    conn.close()