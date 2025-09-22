# main.py
import os
from typing import Dict, List

import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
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


# NEW: HTML page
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


if __name__ == "__main__":
    # Run with: python main.py
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
