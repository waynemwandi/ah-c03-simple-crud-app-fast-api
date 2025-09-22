# Squad 5 | Student Records — OOP, APIs & MySQL Integration Assignment

A minimal FastAPI app that connects to MySQL and shows a Bootstrap table of students. Includes a JSON API and HTML UI with create, edit, and delete.

## Prerequisites

- Python 3.11+
- MySQL (local or reachable on the network)

## Setup

    python -m venv .venv
    # Windows PowerShell:
    .\.venv\Scripts\Activate.ps1

    pip install fastapi uvicorn "SQLAlchemy>=2.0" pymysql python-dotenv jinja2

Create a `.env` file in the project root:
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=root
DB_PASS=REPLACE_ME
DB_NAME=student_records

## Database (run once)

    CREATE DATABASE IF NOT EXISTS student_records;
    USE student_records;

    CREATE TABLE IF NOT EXISTS students (
      id INT AUTO_INCREMENT PRIMARY KEY,
      name VARCHAR(100) NOT NULL,
      age INT NOT NULL,
      email VARCHAR(100) NOT NULL
    );

    INSERT INTO students (name, age, email) VALUES
    ('Alice Omolo', 21, 'alice.omolo@gmail.com'),
    ('Brian Kamau', 23, 'brian.kamau@gmail.com'),
    ('Charles Abdi', 20, 'charles.abdi@gmail.com');

## Run

    python main.py

- HTML: <http://127.0.0.1:8000/>
- API: <http://127.0.0.1:8000/students>
- Docs: <http://127.0.0.1:8000/docs>

## Endpoints

- GET /students → JSON list of students
- / → HTML table (Bootstrap)
- POST /students → create
- POST /students/{id}/update → update
- POST /students/{id}/delete → delete
