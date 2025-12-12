from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine
from app.routers import auth, users, courses, lessons, notification, forum

# Create database tables automatically
Base.metadata.create_all(bind=engine)

# Initialize FastAPI App
app = FastAPI(
    title="Course Management System",
    description="FastAPI backend with RBAC, Courses, Lessons, Notifications, and Forum.",
    version="1.0.0",
)

# CORS (optional but recommended)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],     # Set your frontend domain in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include all routers
app.include_router(auth.router)             # Authentication + JWT
app.include_router(users.router)            # Users + RBAC
app.include_router(courses.router)          # Courses module
app.include_router(lessons.router)          # Lessons module
app.include_router(notification.router)     # Notification module
app.include_router(forum.router)            # Forum / discussion module

# Default Root Route
@app.get("/")
def home():
    return {"message": "Course Management System API is running 🚀"}
