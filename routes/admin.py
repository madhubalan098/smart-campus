"""
Admin Module: Smart Campus Management
Handles Registration of Students, Faculty, and courses.
"""

from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user
from models import User, Student, Faculty, Course, Attendance, Marks, db, Enrollment
from datetime import datetime
from functools import wraps

admin = Blueprint('admin', __name__)

def admin_required(f):
    """Decorator to ensure only admins can access a specific route."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != 'admin':
            flash('Access denied. Admin privileges required.')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

# --- Dashboard & Management Lists ---

@admin.route('/dashboard')
@login_required
@admin_required
def dashboard():
    """Main Admin panel showing recent activity."""
    # Note: Summary cards were removed as per client request for minimalist UI
    recent_students = Student.query.order_by(Student.id.desc()).limit(5).all()
    return render_template('dashboard_admin.html', recent_students=recent_students)

@admin.route('/students')
@login_required
@admin_required
def manage_students():
    """Directory of all registered students."""
    students = Student.query.join(User).all()
    return render_template('manage_students.html', students=students)

@admin.route('/faculty')
@login_required
@admin_required
def manage_faculty():
    """Directory of all registered faculty members."""
    faculties = Faculty.query.join(User).all()
    return render_template('manage_faculty.html', faculties=faculties)

@admin.route('/courses')
@login_required
@admin_required
def manage_courses():
    """Curriculum overview showing courses and assigned faculty."""
    courses = Course.query.join(Faculty).join(User).all()
    return render_template('manage_courses.html', courses=courses)

# --- Registration Routes ---

@admin.route('/add_student', methods=['GET', 'POST'])
@login_required
@admin_required
def add_student():
    """Form to register a new student and their credentials."""
    if request.method == 'POST':
        user = User(name=request.form.get('name'), email=request.form.get('email'), role='student')
        user.set_password(request.form.get('password'))
        db.session.add(user)
        db.session.commit()

        student = Student(user_id=user.id, roll_no=request.form.get('roll_no'), 
                          department=request.form.get('department'), year=int(request.form.get('year')))
        db.session.add(student)
        db.session.commit()

        flash(f'Student {user.name} added successfully!')
        return redirect(url_for('admin.manage_students'))

    return render_template('add_student.html')

@admin.route('/add_faculty', methods=['GET', 'POST'])
@login_required
@admin_required
def add_faculty():
    """Form to register a new faculty member."""
    if request.method == 'POST':
        user = User(name=request.form.get('name'), email=request.form.get('email'), role='faculty')
        user.set_password(request.form.get('password'))
        db.session.add(user)
        db.session.commit()

        faculty = Faculty(user_id=user.id, department=request.form.get('department'))
        db.session.add(faculty)
        db.session.commit()

        flash(f'Faculty {user.name} added successfully!')
        return redirect(url_for('admin.manage_faculty'))

    return render_template('add_faculty.html')

@admin.route('/add_course', methods=['GET', 'POST'])
@login_required
@admin_required
def add_course():
    """Form to create a new course and set its semester duration."""
    faculties = Faculty.query.join(User).all()
    if request.method == 'POST':
        s_date = datetime.strptime(request.form.get('start_date'), '%Y-%m-%d').date() if request.form.get('start_date') else None
        e_date = datetime.strptime(request.form.get('end_date'), '%Y-%m-%d').date() if request.form.get('end_date') else None

        course = Course(course_name=request.form.get('course_name'), faculty_id=request.form.get('faculty_id'), 
                        start_date=s_date, end_date=e_date)
        db.session.add(course)
        db.session.commit()

        flash('Course created and duration set successfully!')
        return redirect(url_for('admin.manage_courses'))

    return render_template('add_course.html', faculties=faculties)

@admin.route('/enroll_student', methods=['GET', 'POST'])
@login_required
@admin_required
def enroll_student():
    """Maps a student to a specific course enrollment."""
    students = Student.query.join(User).all()
    courses = Course.query.all()
    
    if request.method == 'POST':
        student_id = request.form.get('student_id')
        course_id = request.form.get('course_id')

        # Prevent double enrollment
        if Enrollment.query.filter_by(student_id=student_id, course_id=course_id).first():
            flash('This student is already enrolled in the selected course.')
        else:
            db.session.add(Enrollment(student_id=student_id, course_id=course_id))
            db.session.commit()
            flash('Enrollment completed successfully!')

        return redirect(url_for('admin.dashboard'))

    return render_template('enroll_student.html', students=students, courses=courses)
