from sqlalchemy import Column, Integer, String, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.database import Base

class Course(Base):
    __tablename__ = "courses"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(Text)
    syllabus_url = Column(String)

    modules = relationship("Module", back_populates="course")
    students = relationship("Enrollment", back_populates="course")
    forums = relationship("Forum", back_populates="course")


class Module(Base):
    __tablename__ = "modules"
    id = Column(Integer, primary_key=True)
    course_id = Column(Integer, ForeignKey("courses.id"))
    title = Column(String)
    description = Column(Text)

    lessons = relationship("Lesson", back_populates="module")
    course = relationship("Course", back_populates="modules")


class Lesson(Base):
    __tablename__ = "lessons"
    id = Column(Integer, primary_key=True)
    module_id = Column(Integer, ForeignKey("modules.id"))
    title = Column(String)
    content_type = Column(String)
    content_url = Column(String)

    module = relationship("Module", back_populates="lessons")


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String, unique=True)
    role = Column(String)
    batch = Column(String, nullable=True)

    enrollments = relationship("Enrollment", back_populates="student")
    notifications = relationship("Notification", back_populates="user")
    forums = relationship("Forum", back_populates="user")


class Enrollment(Base):
    __tablename__ = "enrollments"
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey("users.id"))
    course_id = Column(Integer, ForeignKey("courses.id"))

    student = relationship("User", back_populates="enrollments")
    course = relationship("Course", back_populates="students")


class Notification(Base):
    __tablename__ = "notifications"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    message = Column(String)

    user = relationship("User", back_populates="notifications")


class Forum(Base):
    __tablename__ = "forums"
    id = Column(Integer, primary_key=True)
    course_id = Column(Integer, ForeignKey("courses.id"))
    user_id = Column(Integer, ForeignKey("users.id"))
    message = Column(Text)

    course = relationship("Course", back_populates="forums")
    user = relationship("User", back_populates="forums")
