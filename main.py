# main.py
import os
from typing import Dict, List

import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError

# Load .env
load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
DB_NAME = os.getenv("DB_NAME")

# Database Connection String
DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}?charset=utf8mb4"
)
# Create a single engine; pool_pre_ping avoids stale connections
engine = create_engine(DATABASE_URL, pool_pre_ping=True, future=True)
app = FastAPI(title="Student Records API")

# Point to the ./templates folder
templates = Jinja2Templates(directory="templates")


# Render HTML page at Root URL "/"
@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    try:
        with engine.connect() as conn:
            rows = (
                conn.execute(
                    text("SELECT id, name, age, email FROM students ORDER BY id;")
                )
                .mappings()
                .all()
            )
            students = [dict(r) for r in rows]
    except SQLAlchemyError as e:
        raise HTTPException(status_code=500, detail=str(e))

    return templates.TemplateResponse(
        "index.html", {"request": request, "students": students}
    )


# GET all students
@app.get("/students")
def get_students() -> List[Dict]:
    """
    Return all rows from student_records.students as JSON.
    """
    try:
        with engine.connect() as conn:
            rows = (
                conn.execute(
                    text("SELECT id, name, age, email FROM students ORDER BY id;")
                )
                .mappings()
                .all()
            )
            return [dict(r) for r in rows]
    except SQLAlchemyError as e:
        raise HTTPException(status_code=500, detail=str(e))


# POST a new student
@app.post("/students")
def create_student(name: str = Form(...), age: int = Form(...), email: str = Form(...)):
    """
    Create a new student record.
    """
    try:
        with engine.begin() as conn:
            conn.execute(
                text(
                    "INSERT INTO students (name, age, email) VALUES (:name, :age, :email)"
                ),
                {"name": name, "age": age, "email": email},
            )
    except SQLAlchemyError as e:
        raise HTTPException(status_code=500, detail=str(e))
    return RedirectResponse(url="/", status_code=303)


# Update an existing student
@app.post("/students/{student_id}/update")
def update_student(
    student_id: int, name: str = Form(...), age: int = Form(...), email: str = Form(...)
):
    try:
        with engine.begin() as conn:
            conn.execute(
                text(
                    "UPDATE students SET name=:name, age=:age, email=:email WHERE id=:id"
                ),
                {"id": student_id, "name": name, "age": age, "email": email},
            )
    except SQLAlchemyError as e:
        raise HTTPException(status_code=500, detail=str(e))
    return RedirectResponse(url="/", status_code=303)


# Delete a student
@app.post("/students/{student_id}/delete")
def delete_student(student_id: int):
    try:
        with engine.begin() as conn:
            conn.execute(text("DELETE FROM students WHERE id=:id"), {"id": student_id})
    except SQLAlchemyError as e:
        raise HTTPException(status_code=500, detail=str(e))
    return RedirectResponse(url="/", status_code=303)


if __name__ == "__main__":
    # Run with: python main.py
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
