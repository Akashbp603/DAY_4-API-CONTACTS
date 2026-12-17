from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

#define the request structure
class Student(BaseModel):
    name: str = Field(min_length=1,)
    department: str = Field(min_length=1,)
    department: str = Field(min_length=1,)
    age: int = Field(gt=0)

    # create one api endpoint
    @app.post("/students", status_code=201)
    def create_student(student: Student):
        return{
            "message": "Student created successfully",
            "student": {
                "name": student.name,
                "department": student.department,
                "age": student.age
            }
        }