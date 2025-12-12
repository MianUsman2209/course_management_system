Course Management System – FastAPI

A fully-functional Course Management System built with FastAPI, designed to manage courses, students, enrollments, authentication, and more.
This project follows clean folder structure, modular design, and modern backend development standards.

🚀 Features
🔐 Authentication

User registration

Login with JWT tokens

Password hashing

Role-based workflows (Admin / Instructor / Student)

🎓 Course Management

Create, update, delete courses

Assign instructors

Fetch course details

🧑‍🎓 Student Management

Add students

Manage profiles

View enrolled courses

📝 Enrollments

Enroll students in a course

Fetch enrollment list

Remove enrollment

🗂 Clean Architecture

routers/ for routes

models/ for SQLAlchemy models

schemas/ for Pydantic schemas

core/ for JWT + config

utils/ for hashing & common utilities

🛠 Tech Stack
Component	Technology
Backend Framework	FastAPI
Database	PostgreSQL
ORM	SQLAlchemy
Authentication	JWT (OAuth2PasswordBearer)
Migration	Alembic (if added)
Environment	Python 3.x
📁 Project Folder Structure
course_management_system/
│── app/
│   ├── main.py
│   ├── core/
│   ├── routers/
│   ├── models/
│   ├── schemas/
│   ├── utils/
│   ├── database.py
│── venv/
│── requirements.txt
│── README.md

⚙️ Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/MianUsman2209/course_management_system.git
cd course_management_system

2️⃣ Create Virtual Environment
python -m venv venv

3️⃣ Activate Virtual Environment

Windows:

venv\Scripts\activate

4️⃣ Install Dependencies
pip install -r requirements.txt

🗄 Database Setup (PostgreSQL)

Create a database:

CREATE DATABASE course_management;


Update your database.py connection URL:

postgresql://username:password@localhost:5432/course_management

▶️ Run the Server
uvicorn app.main:app --reload


Open API Docs:

http://127.0.0.1:8000/docs

🔐 Authentication Flow

Register user → /auth/register

Login user → /auth/login

Receive JWT token

Access protected routes using Bearer Token

📌 Future Improvements

Role-Based Access Control (RBAC)

Instructor dashboards

Student dashboards

Email notifications

Docker setup

Deployment on Render / Railway

🤝 Contributing

Pull requests are welcome!
Open an issue for new features or bugs.

📜 License

This project is open-source under the MIT License.
