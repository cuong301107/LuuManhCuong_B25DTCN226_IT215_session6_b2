from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]

class Student(BaseModel):
    id: int
    code: str
    name: str = Field(min_length=1)
    email: str = Field(min_length=1)
    age: int = Field(gt=0)

@app.post("/students")
def add_student(new: Student):
    for s in students:
        if s["code"] == new.code:
            raise HTTPException(status_code=400, detail="Code trùng")
    students.append(new.dict())
    return new

@app.get("/students")
def get_students(keyword: str = None, min_age: int = None, max_age: int = None):
    result = students

    if keyword:
        k = keyword.lower()
        result = [
            s for s in result
            if k in s["name"].lower() or k in s["code"].lower() or k in s["email"].lower()
        ]

    if min_age is not None:
        result = [s for s in result if s["age"] >= min_age]

    if max_age is not None:
        result = [s for s in result if s["age"] <= max_age]

    return result

@app.get("/students/{student_id}")
def get_student(student_id: int):
    for s in students:
        if s["id"] == student_id:
            return s
    raise HTTPException(status_code=404, detail="Student not found")

@app.put("/students/{student_id}")
def update_student(student_id: int, data: Student):
    for i, s in enumerate(students):
        if s["id"] == student_id:
            for other in students:
                if other["code"] == data.code and other["id"] != student_id:
                    raise HTTPException(status_code=400, detail="Code trùng")
            students[i] = data.dict()
            return data
    raise HTTPException(status_code=404, detail="Student not found")


@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for s in students:
        if s["id"] == student_id:
            students.remove(s)
            return {"message": "Đã xóa"}
    raise HTTPException(status_code=404, detail="Student not found")
