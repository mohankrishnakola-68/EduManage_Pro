from fastapi import FastAPI
from pydantic import BaseModel,Field

import db
app = FastAPI()


@app.on_event("startup")
def startup():
    db.create_table()


class Student(BaseModel):
    name: str = Field(...,min_length=6, max_length=50)
    age: int = Field(...,gt=15,lt=30)
    email: str = Field(...,min_length=6,max_length=50)
    course: str= Field(..., min_length=6,max_length=20)
    fee: float = Field(...,gt=0)


@app.post("/student")
def create_student(student: Student):
    return db.create_student(student)


@app.get("/students")
def get_all_students():
    return db.get_students()

@app.get("/students/{student_id}")
def get_student_id(student_id: int):
        return db.get_student_id(student_id)

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    return db.delete_student(student_id)

@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    return db.update_student(student_id, student)
