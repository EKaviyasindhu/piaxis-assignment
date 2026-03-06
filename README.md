#PiAxis Mini Detail Library

A small full-stack application that allows users to explore architectural construction details, search for specific details, and get suggested details based on building conditions.

---

Tech Stack

- Backend: Python (FastAPI)
- Database: PostgreSQL (Supabase)
- ORM: SQLAlchemy
- Frontend: HTML + JavaScript
- Security: Row Level Security (RLS)

---

Features

- View architectural construction details
- Search details using keywords
- Suggest the correct detail based on:
  - Host element
  - Adjacent element
  - Exposure
- Row Level Security (RLS) enabled in PostgreSQL
- Indexed search for better performance
- Simple frontend interface to interact with APIs

---

Project Structure

piaxis_assignment
│
├── app
│   ├── database.py
│   ├── main.py
│   └── schemas.py
│
├── frontend
│   └── index.html
│
├── schema.sql
├── requirements.txt
├── README.md
└── .gitignore

---

#API Endpoints

Get All Details

GET /details

Search Details

GET /details/search?q=wall

Suggest Detail

POST /suggest-detail

Example request body:

{
  "host_element": "External Wall",
  "adjacent_element": "Slab",
  "exposure": "External"
}

---

Setup Instructions

1️⃣ Install Dependencies

pip install -r requirements.txt

2️⃣ Create Database

Run the SQL script in PostgreSQL / Supabase:

schema.sql

This will create:

- tables
- seed data
- indexes
- Row Level Security policies

---

3️⃣ Run Backend Server

uvicorn app.main:app --reload

Server will run at:

http://127.0.0.1:8000

API documentation available at:

http://127.0.0.1:8000/docs

---

4️⃣ Open Frontend

Open the file in browser:

frontend/index.html

You can now:

- Load architectural details
- Search details
- Get detail suggestions

---

Database Security

Row Level Security (RLS) is enabled to ensure controlled access to database rows.

Public read policies are applied for the assignment demo.

---

Author

Kaviya Sindhu