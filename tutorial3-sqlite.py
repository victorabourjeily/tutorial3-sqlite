import sqlite3

db = sqlite3.connect("students.db")
db.execute("PRAGMA foreign_keys=on")
cursor = db.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS student(
    student_id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS registered_courses(
    student_id INTEGER,
    course_id INTEGER,
    PRIMARY KEY(student_id, course_id),
    FOREIGN KEY(student_id) REFERENCES student(student_id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS grades(
    student_id INTEGER,
    course_id INTEGER,
    grade REAL,
    PRIMARY KEY(student_id, course_id),
    FOREIGN KEY(student_id) REFERENCES student(student_id)
)
""")

cursor.execute("INSERT OR IGNORE INTO student VALUES(202401310,'Mirna Azouri',21)")
cursor.execute("INSERT OR IGNORE INTO student VALUES(195487,'Dany Solh',20)")

cursor.execute("INSERT OR IGNORE INTO registered_courses VALUES(202401310,350)")
cursor.execute("INSERT OR IGNORE INTO registered_courses VALUES(202401310,311)")
cursor.execute("INSERT OR IGNORE INTO registered_courses VALUES(195487,350)")

cursor.execute("INSERT OR REPLACE INTO grades VALUES(202401310,350,93.5)")
cursor.execute("INSERT OR REPLACE INTO grades VALUES(202401310,311,88)")
cursor.execute("INSERT OR REPLACE INTO grades VALUES(195487,350,72)")

db.commit()

sid = 202401310

cursor.execute("""
SELECT student_id, course_id, grade
FROM grades
WHERE student_id = ?
ORDER BY grade DESC
LIMIT 1
""", (sid,))
max_row = cursor.fetchone()

cursor.execute("SELECT AVG(grade) FROM grades WHERE student_id = ?", (sid,))
avg_row = cursor.fetchone()

print("Max grade:", max_row)
print("Average grade:", avg_row[0])

db.close()
