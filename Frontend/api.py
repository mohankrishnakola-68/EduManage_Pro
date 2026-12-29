
import requests

API_URL = "http://127.0.0.1:8000"


# GET - Fetch all students
def get_all_students():
    response = requests.get(f"{API_URL}/students")
    response.raise_for_status()
    return response.json()


# POST - Add a new student
def add_student(student):
    response = requests.post(
        f"{API_URL}/student",
        json=student
    )
    response.raise_for_status()
    return response.json()


# GET - Fetch student by ID
def get_student(student_id):
    response = requests.get(
        f"{API_URL}/students/{student_id}"
    )
    response.raise_for_status()
    return response.json()


# PUT - Update student
def update_student(student_id, student):
    response = requests.put(
        f"{API_URL}/students/{student_id}",
        json=student
    )
    response.raise_for_status()
    return response.json()


# DELETE - Delete student
def delete_student(student_id):
    response = requests.delete(
        f"{API_URL}/students/{student_id}"
    )
    response.raise_for_status()
    return response.json()
