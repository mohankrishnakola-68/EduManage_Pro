import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Mohan@1110",
        database="edumanage_pro"
    )


def create_table():
    connection = get_connection()
    cursor = connection.cursor()

    query = """
    CREATE TABLE IF NOT EXISTS student (
    Id INT AUTO_INCREMENT PRIMARY KEY,
    Name VARCHAR(255) NOT NULL,
    age INT NOT NULL,
    email VARCHAR(255) NOT NULL,
    Course VARCHAR(255) NOT NULL,
    FEE DECIMAL(10,2) NOT NULL
    )
    """
    cursor.execute(query)
    connection.commit()
    cursor.close()
    connection.close()
    print("Table created successfully")


def create_student(student):
    connection = get_connection()
    cursor = connection.cursor()
    query = """
    INSERT INTO student (Name, age, email, Course, Fee)
    VALUES (%s, %s, %s, %s, %s)
    """

    values = (
        student.name,
        student.age,
        student.email,
        student.course,
        student.fee
    )
    cursor.execute(query, values)
    connection.commit()
    cursor.close()
    connection.close()
    return{ "message": "Student created successfully" }

def get_students():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    query = "select * from student"
    cursor.execute(query)
    students=cursor.fetchall()
    cursor.close()
    connection.close()
    return students

def get_student_id(id: int):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    query = "select * from student where id = %s"
    cursor.execute(query, (id,))
    student = cursor.fetchone()
    cursor.close()
    connection.close()
    return student

def delete_student(id):
    connection = get_connection()
    cursor = connection.cursor()
    query = "delete from student where id = %s"
    cursor.execute(query, (id,))
    connection.commit()
    cursor.close()
    connection.close()
    return{ "message": "Student deleted successfully" }

def update_student(id, student):
    connection = get_connection()
    cursor = connection.cursor()
    query = """
    UPDATE student
    SET Name=%s, age=%s, email=%s, Course=%s, Fee=%s
    WHERE id=%s
    """
    values = (
        student.name,
        student.age,
        student.email,
        student.course,
        student.fee,
        id
    )
    cursor.execute(query, values)
    connection.commit()
    updated = cursor.rowcount
    cursor.close()
    connection.close()
    return {"message": "Student updated successfully",
            "updated": updated}

