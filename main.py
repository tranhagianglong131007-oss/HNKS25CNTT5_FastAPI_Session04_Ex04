from fastapi import FastAPI , HTTPException
from pydantic import BaseModel, Field , EmailStr

app = FastAPI()

students = [
    {
    "full_name": "Nguyen Van A",
    "email": "vana@gmail.com",
    "age": 20,
    "course": "python",
    "phone": "0987654321"
    }
]

class Student(BaseModel):
    full_name : str = Field(min_length= 3)
    email : EmailStr
    age : int
    course : str
    phone : str



@app.post("/students")
async def add_student(student : Student):
    for student in students:
        if student["email"] == student.email:
            raise HTTPException(
                status_code= 400,
                detail= "Email đã tồn tại!"
            )
    students.append(student)
    return {"message": "thêm sinh viên thành công", "data": students}