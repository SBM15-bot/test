from pydantic import BaseModel, EmailStr, Field

class Student(BaseModel):
    name: str = Field(min_length=3, max_length=30)
    age: float = Field(
        gt=18,
        description="Must be greater than Eighteen"
    )
    contact_email: EmailStr


student_registration = Student(
    name="shubham",
    age=20,
    contact_email="shubh@example.com"
)

print(student_registration)