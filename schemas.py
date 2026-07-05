from pydantic import BaseModel, ConfigDict, EmailStr, Field


# Shared fields used for both create and update
class StudentBase(BaseModel):
    name: str = Field(..., min_length=1)
    email: EmailStr
    age: int = Field(..., gt=0, description="Age must be a positive number")
    course: str = Field(..., min_length=1)


# Used when creating or updating a student (input)
class StudentCreate(StudentBase):
    pass


class StudentUpdate(StudentBase):
    pass


# Used when returning a student (output) — includes the id
class StudentResponse(StudentBase):
    id: int

    # Allows this schema to be created directly from a SQLAlchemy model
    model_config = ConfigDict(from_attributes=True)
