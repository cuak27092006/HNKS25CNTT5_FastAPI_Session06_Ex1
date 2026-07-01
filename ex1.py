from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

class Course(BaseModel):
    code: str
    name: str = Field(..., min_length=1)
    duration: int = Field(..., gt=0)
    fee: int = Field(..., ge=0)

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

def find_course(course_id):
    for c in courses:
        if c["id"] == course_id:
            return c
    return None

@app.post("/courses")
def add_course(course: Course):
    for c in courses:
        if c["code"] == course.code:
            raise HTTPException(400, "Code bị trùng")

    new_course = course.dict()
    new_course["id"] = len(courses) + 1
    courses.append(new_course)
    return new_course

@app.get("/courses")
def get_courses():
    return courses

@app.get("/courses/{course_id}")
def get_course(course_id: int):
    course = find_course(course_id)
    if not course:
        raise HTTPException(404, "Course not found")
    return course

@app.put("/courses/{course_id}")
def update_course(course_id: int, new_data: Course):
    course = find_course(course_id)
    if not course:
        raise HTTPException(404, "Course not found")

    for c in courses:
        if c["code"] == new_data.code and c["id"] != course_id:
            raise HTTPException(400, "Code bị trùng")

    course.update(new_data.dict())
    return course

@app.delete("/courses/{course_id}")
def delete_course(course_id: int):
    course = find_course(course_id)
    if not course:
        raise HTTPException(404, "Course not found")

    courses.remove(course)
    return {"message": "Đã xóa"}