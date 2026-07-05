from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

import models
import schemas
from database import Base, SessionLocal, engine, get_db

# Create all tables in the SQLite database (if they don't already exist)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Management System API")


# 1. Create Student
@app.post("/create-student/", response_model=schemas.StudentResponse, status_code=201)
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    existing = db.query(models.Student).filter(models.Student.email == student.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="A student with this email already exists")

    new_student = models.Student(**student.model_dump())
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student


# 2. Get All Students
@app.get("/students-all/", response_model=list[schemas.StudentResponse])
def get_all_students(db: Session = Depends(get_db)):
    return db.query(models.Student).all()


# 3. Get Single Student by id
@app.get("/student/{id}", response_model=schemas.StudentResponse)
def get_student(id: int, db: Session = Depends(get_db)):
    student = db.query(models.Student).filter(models.Student.id == id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


# 4. Update Student by id
@app.put("/update-students/{id}", response_model=schemas.StudentResponse)
def update_student(id: int, updated: schemas.StudentUpdate, db: Session = Depends(get_db)):
    student = db.query(models.Student).filter(models.Student.id == id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    # Ensure the new email isn't already used by a different student
    email_owner = db.query(models.Student).filter(models.Student.email == updated.email).first()
    if email_owner and email_owner.id != id:
        raise HTTPException(status_code=400, detail="This email is already used by another student")

    for field, value in updated.model_dump().items():
        setattr(student, field, value)

    db.commit()
    db.refresh(student)
    return student


# 5. Delete Student by id
@app.delete("/delete-students/{id}")
def delete_student(id: int, db: Session = Depends(get_db)):
    student = db.query(models.Student).filter(models.Student.id == id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(student)
    db.commit()
    return {"detail": f"Student with id {id} has been deleted"}
