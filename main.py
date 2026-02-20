from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import List, Optional
import uvicorn
import os

app = FastAPI(title="Student Management API")

# Student Model
class Student(BaseModel):
    id: Optional[int] = None
    name: str
    age: int
    grade: str
    email: str

# In-memory database
students_db: List[Student] = [
    Student(id=1, name="John Doe", age=20, grade="A", email="john@example.com"),
    Student(id=2, name="Jany Smith", age=22, grade="B", email="jane@example.com")
]
current_id = 3

# --- CRUD Endpoints ---
@app.get("/api/students", response_model=List[Student])
async def get_students():
    return students_db

@app.post("/api/students", response_model=Student)
async def create_student(student: Student):
    global current_id
    student.id = current_id
    students_db.append(student)
    current_id += 1
    return student

# Serve the frontend
@app.get("/")
async def read_index():
    # Check if file exists to prevent 500 errors
    if os.path.exists("index.html"):
        return FileResponse('index.html')
    return {"error": "index.html not found on server"}

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    # Note: 'app' refers to the FastAPI instance, 'main' refers to this filename
    uvicorn.run(app, host="0.0.0.0", port=port)