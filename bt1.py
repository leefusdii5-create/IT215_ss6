from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI(
    title="Course Manager API",
    version="1.0.0"
)

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]


class CourseSchema(BaseModel):
    code: str
    name: str = Field(..., min_length=1)
    duration: int = Field(..., gt=0)
    fee: int = Field(..., ge=0)


# Thêm khóa học
@app.post("/courses", tags=["Courses"])
def create_course(course: CourseSchema):
    for item in courses:
        if item["code"] == course.code:
            return {
                "status_code": 400,
                "message": "Course code already exists"
            }

    course_id = len(courses) + 1

    new_course = {
        "id": course_id,
        "code": course.code,
        "name": course.name,
        "duration": course.duration,
        "fee": course.fee
    }

    courses.append(new_course)

    return {
        "status_code": 201,
        "message": "Thêm khóa học thành công",
        "data": new_course
    }


# Lấy danh sách + tìm kiếm + lọc
@app.get("/courses", tags=["Courses"])
def get_all_courses(
    keyword: Optional[str] = None,
    min_fee: Optional[int] = None,
    max_fee: Optional[int] = None
):
    result = []

    for course in courses:

        if keyword:
            if keyword.lower() not in course["name"].lower() and keyword.lower() not in course["code"].lower():
                continue

        if min_fee is not None:
            if course["fee"] < min_fee:
                continue

        if max_fee is not None:
            if course["fee"] > max_fee:
                continue

        result.append(course)

    return {
        "status_code": 200,
        "message": "Lấy danh sách khóa học thành công",
        "data": result
    }


# Lấy chi tiết khóa học
@app.get("/courses/{course_id}", tags=["Courses"])
def get_course_by_id(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return {
                "status_code": 200,
                "message": "Lấy khóa học thành công",
                "data": course
            }

    return {
        "status_code": 404,
        "message": "Course not found"
    }


# Cập nhật khóa học
@app.put("/courses/{course_id}", tags=["Courses"])
def update_course(course_id: int, course: CourseSchema):

    for item in courses:
        if item["code"] == course.code and item["id"] != course_id:
            return {
                "status_code": 400,
                "message": "Course code already exists"
            }

    for item in courses:
        if item["id"] == course_id:
            item["code"] = course.code
            item["name"] = course.name
            item["duration"] = course.duration
            item["fee"] = course.fee

            return {
                "status_code": 200,
                "message": "Cập nhật khóa học thành công",
                "data": item
            }

    return {
        "status_code": 404,
        "message": "Course not found"
    }


# Xóa khóa học
@app.delete("/courses/{course_id}", tags=["Courses"])
def delete_course(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            courses.remove(course)

            return {
                "status_code": 200,
                "message": "Xóa khóa học thành công",
                "data": course
            }

    return {
        "status_code": 404,
        "message": "Course not found"
    }