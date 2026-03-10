"""
Database Models for Smart Campus Management System
This file defines the schema for the SQLite database using SQLAlchemy.
"""

from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

db = SQLAlchemy()

class User(UserMixin, db.Model):
    """Core User table for Authentication (Admin, Faculty, Student)."""
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False) # Roles: 'admin', 'faculty', 'student'

    # Links to profile tables
    student_profile = db.relationship('Student', backref='user', uselist=False)
    faculty_profile = db.relationship('Faculty', backref='user', uselist=False)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Student(db.Model):
    """Stores academic details for Students."""
    __tablename__ = 'students'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    roll_no = db.Column(db.String(20), unique=True, nullable=False)
    department = db.Column(db.String(50), nullable=False)
    year = db.Column(db.Integer, nullable=False)

    enrollments = db.relationship('Enrollment', backref='student')
    attendance = db.relationship('Attendance', backref='student')
    marks = db.relationship('Marks', backref='student')

class Faculty(db.Model):
    """Stores professional details for Faculty."""
    __tablename__ = 'faculty'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    department = db.Column(db.String(50), nullable=False)
    
    courses = db.relationship('Course', backref='faculty')

class Course(db.Model):
    """Stores Course/Subject information with semester duration."""
    __tablename__ = 'courses'
    id = db.Column(db.Integer, primary_key=True)
    course_name = db.Column(db.String(100), nullable=False)
    faculty_id = db.Column(db.Integer, db.ForeignKey('faculty.id'), nullable=False)
    
    # Semester scheduling
    start_date = db.Column(db.Date, nullable=True)
    end_date = db.Column(db.Date, nullable=True)

    enrollments = db.relationship('Enrollment', backref='course')
    attendance = db.relationship('Attendance', backref='course')
    marks = db.relationship('Marks', backref='course')

class Enrollment(db.Model):
    """Maps Students to Courses they are currently taking."""
    __tablename__ = 'enrollment'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    course_id = db.Column(db.Integer, db.ForeignKey('courses.id'), nullable=False)

class Attendance(db.Model):
    """Daily attendance logs for each student/course pairing."""
    __tablename__ = 'attendance'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    course_id = db.Column(db.Integer, db.ForeignKey('courses.id'), nullable=False)
    date = db.Column(db.Date, default=datetime.utcnow, nullable=False)
    status = db.Column(db.String(10), nullable=False) # 'Present' or 'Absent'

class Marks(db.Model):
    """Stores Internal and External examination marks."""
    __tablename__ = 'marks'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    course_id = db.Column(db.Integer, db.ForeignKey('courses.id'), nullable=False)
    internal = db.Column(db.Float, default=0.0) # Max 40
    external = db.Column(db.Float, default=0.0) # Max 60
    total = db.Column(db.Float, default=0.0)    # Auto-calculated
    grade = db.Column(db.String(2), nullable=False)
