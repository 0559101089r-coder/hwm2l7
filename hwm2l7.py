# Cоздать базу данных для студентов таблицы 
# Студент 
# Курсы 

# поля на свое усмотрение, как будет лучше

# между таблицами будет связь 

# Должно быть CRUD система 

import sqlite3

conn = sqlite3.connect('student.db')
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS course (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS student (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        course_id INTEGER,
        FOREIGN KEY (course_id) REFERENCES course(id)
    )
""")

cursor.execute("""
    INSERT INTO course (name)
    VALUES(?), (?), (?)
""", ("Mathematics", "Physics", "Chemistry"))

cursor.execute("""
    INSERT INTO student (name, age, course_id)
    VALUES (?, ?, ?), (?, ?, ?)
""", ("Раяна", 15, 1, "Мухсина", 16, 2))

cursor.execute("SELECT * FROM student")
students = cursor.fetchall()
for student in students:
    print(student)

cursor.execute("""
    UPDATE student    
    SET name = ?,
    age = ?,    
    course_id = ?
    WHERE id = ?        
""", ("Раяна", 15, 1, 1))

cursor.execute("""     
      DELETE FROM student
      WHERE id = ?
""", (1,))

conn.commit()
conn.close()

