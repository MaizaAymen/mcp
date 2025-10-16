"""
FastAPI Backend for Student Registration System
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional
import uvicorn

app = FastAPI(title="Student Registration System")

# In-memory database (replace with actual database in production)
students_db = {}
next_id = 1


class Student(BaseModel):
    """Student model with validation"""
    id: Optional[int] = None
    nom: str = Field(..., min_length=1, description="Last name")
    prenom: str = Field(..., min_length=1, description="First name")
    email: EmailStr = Field(..., description="Email address")
    mdp: str = Field(..., min_length=4, description="Password")
    role: str = Field(..., description="Role (e.g., student, admin)")
    phone: str = Field(..., min_length=6, description="Phone number")
    bio: str = Field(..., description="Biography")
    specialite: str = Field(..., description="Specialization/Major")
    ville: str = Field(..., description="City")


@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "Student Registration System API"}


@app.get("/students", response_model=List[Student])
async def list_students():
    """Get all registered students"""
    return list(students_db.values())


@app.get("/students/{student_id}", response_model=Student)
async def get_student(student_id: int):
    """Get a specific student by ID"""
    if student_id not in students_db:
        raise HTTPException(status_code=404, detail=f"Student with ID {student_id} not found")
    return students_db[student_id]


@app.post("/students", response_model=Student)
async def register_student(student: Student):
    """Register a new student"""
    global next_id
    
    # Check for duplicate email
    for existing_student in students_db.values():
        if existing_student.email == student.email:
            raise HTTPException(status_code=400, detail="A student with this email already exists")
    
    # Assign ID if not provided
    if student.id is None:
        student.id = next_id
        next_id += 1
    else:
        # Check if ID already exists
        if student.id in students_db:
            raise HTTPException(status_code=400, detail=f"Student with ID {student.id} already exists")
        next_id = max(next_id, student.id + 1)
    
    # Save student
    students_db[student.id] = student
    return student


@app.delete("/students/{student_id}")
async def delete_student(student_id: int):
    """Delete a student by ID"""
    if student_id not in students_db:
        raise HTTPException(status_code=404, detail=f"Student with ID {student_id} not found")
    del students_db[student_id]
    return {"message": f"Student with ID {student_id} has been deleted"}


if __name__ == "__main__":
    print("Starting Student Registration System Backend...")
    print("API will be available at: http://localhost:8000")
    print("API documentation at: http://localhost:8000/docs")
    uvicorn.run(app, host="0.0.0.0", port=8000)
