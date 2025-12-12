from pydantic import BaseModel, EmailStr
from typing import Optional

# ------------------------
# AUTH SCHEMAS
# ------------------------
class RegisterSchema(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: str
    batch: Optional[str] = None

class LoginResponse(BaseModel):
    access_token: str
    token_type: str


# ------------------------
# COURSE SCHEMAS
# ------------------------
class CourseBase(BaseModel):
    title: str
    description: str
    syllabus_url: Optional[str] = None

class CourseCreate(CourseBase):
    pass

class Course(CourseBase):
    id: int

    class Config:
        orm_mode = True


# ------------------------
# MODULE SCHEMAS
# ------------------------
class ModuleBase(BaseModel):
    title: str
    description: str

class ModuleCreate(ModuleBase):
    course_id: int

class Module(ModuleBase):
    id: int
    course_id: int

    class Config:
        orm_mode = True


# ------------------------
# LESSON SCHEMAS
# ------------------------
class LessonBase(BaseModel):
    title: str
    content_type: str
    content_url: str

class LessonCreate(LessonBase):
    module_id: int

class Lesson(LessonBase):
    id: int
    module_id: int

    class Config:
        orm_mode = True


# ------------------------
# USER SCHEMAS
# ------------------------
class UserBase(BaseModel):
    name: str
    email: EmailStr
    role: str
    batch: Optional[str] = None

class UserCreate(UserBase):
    password: str  # needed during registration

class User(UserBase):
    id: int

    class Config:
        orm_mode = True


# ------------------------
# ENROLLMENT SCHEMAS
# ------------------------
class EnrollmentCreate(BaseModel):
    student_id: int
    course_id: int

class Enrollment(BaseModel):
    id: int
    student_id: int
    course_id: int

    class Config:
        orm_mode = True


# ------------------------
# NOTIFICATION SCHEMAS
# ------------------------
class NotificationCreate(BaseModel):
    user_id: int
    message: str

class Notification(NotificationCreate):
    id: int

    class Config:
        orm_mode = True


# ------------------------
# FORUM SCHEMAS
# ------------------------
class ForumCreate(BaseModel):
    course_id: int
    user_id: int
    message: str

class Forum(ForumCreate):
    id: int

    class Config:
        orm_mode = True
