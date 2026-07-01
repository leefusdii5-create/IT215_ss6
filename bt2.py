from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI(
    title="Student Manager API",
    version="1.0.0"
)

students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]


class StudentSchema(BaseModel):
    code: str
    name: str = Field(..., min_length=1)
    email: str = Field(..., min_length=1)
    age: int = Field(..., gt=0)


# Thêm học viên
@app.post("/students", tags=["Students"])
def create_student(student: StudentSchema):
    for item in students:
        if item["code"] == student.code:
            return {
                "status_code": 400,
                "message": "Student code already exists"
            }

    student_id = len(students) + 1

    new_student = {
        "id": student_id,
        "code": student.code,
        "name": student.name,
        "email": student.email,
        "age": student.age
    }

    students.append(new_student)

    return {
        "status_code": 201,
        "message": "Thêm học viên thành công",
        "data": new_student
    }


# Lấy danh sách + tìm kiếm + lọc
@app.get("/students", tags=["Students"])
def get_all_students(
    keyword: Optional[str] = None,
    min_age: Optional[int] = None,
    max_age: Optional[int] = None
):
    result = []

    for student in students:

        if keyword:
            if (
                keyword.lower() not in student["name"].lower()
                and keyword.lower() not in student["code"].lower()
                and keyword.lower() not in student["email"].lower()
            ):
                continue

        if min_age is not None:
            if student["age"] < min_age:
                continue

        if max_age is not None:
            if student["age"] > max_age:
                continue

        result.append(student)

    return {
        "status_code": 200,
        "message": "Lấy danh sách học viên thành công",
        "data": result
    }


# Lấy chi tiết học viên
@app.get("/students/{student_id}", tags=["Students"])
def get_student_by_id(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return {
                "status_code": 200,
                "message": "Lấy học viên thành công",
                "data": student
            }

    return {
        "status_code": 404,
        "message": "Student not found"
    }


# Cập nhật học viên
@app.put("/students/{student_id}", tags=["Students"])
def update_student(student_id: int, student: StudentSchema):

    for item in students:
        if item["code"] == student.code and item["id"] != student_id:
            return {
                "status_code": 400,
                "message": "Student code already exists"
            }

    for item in students:
        if item["id"] == student_id:
            item["code"] = student.code
            item["name"] = student.name
            item["email"] = student.email
            item["age"] = student.age

            return {
                "status_code": 200,
                "message": "Cập nhật học viên thành công",
                "data": item
            }

    return {
        "status_code": 404,
        "message": "Student not found"
    }


# Xóa học viên
@app.delete("/students/{student_id}", tags=["Students"])
def delete_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            students.remove(student)

            return {
                "status_code": 200,
                "message": "Xóa học viên thành công",
                "data": student
            }

    return {
        "status_code": 404,
        "message": "Student not found"
    }