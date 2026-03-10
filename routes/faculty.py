"""
Faculty Module: Smart Campus management
Handles Attendance entry, Marks entry, and Performance monitoring.
"""

from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from models import db, Student, Course, Enrollment, Attendance, Marks
from utils.email_service import send_risk_alert
from datetime import datetime

faculty = Blueprint('faculty', __name__)

@faculty.route('/dashboard')
@login_required
def dashboard():
    """Main landing page for Faculty displaying portal summary."""
    faculty_profile = current_user.faculty_profile
    courses = Course.query.filter_by(faculty_id=faculty_profile.id).all()
    
    # Calculate simple stats for summary
    course_count = len(courses)
    total_students = Student.query.join(Enrollment).filter(Enrollment.course_id.in_([c.id for c in courses])).distinct().count() if courses else 0
    
    return render_template('dashboard_faculty.html', 
                           course_count=course_count, 
                           total_students=total_students)

@faculty.route('/attendance_management')
@login_required
def attendance_management():
    """Allows faculty to choose a course for attendance entry."""
    faculty_profile = current_user.faculty_profile
    courses = Course.query.filter_by(faculty_id=faculty_profile.id).all()
    return render_template('faculty/attendance_select.html', courses=courses)

@faculty.route('/marks_management')
@login_required
def marks_management():
    """Allows faculty to choose a course for marks entry."""
    faculty_profile = current_user.faculty_profile
    courses = Course.query.filter_by(faculty_id=faculty_profile.id).all()
    return render_template('faculty/marks_select.html', courses=courses)

@faculty.route('/notifications')
@login_required
def notifications():
    """Lists students identified as 'At Risk' (Low Attendance < 75% or Marks < 40)."""
    faculty_profile = current_user.faculty_profile
    courses = Course.query.filter_by(faculty_id=faculty_profile.id).all()
    risk_students = []
    
    for course in courses:
        students = Student.query.join(Enrollment).filter(Enrollment.course_id == course.id).all()
        for student in students:
            # Attendance Statistics
            total_days = Attendance.query.filter_by(student_id=student.id, course_id=course.id).count()
            present_days = Attendance.query.filter_by(student_id=student.id, course_id=course.id, status='Present').count()
            attendance_pct = (present_days / total_days * 100) if total_days > 0 else 100
            
            # Academic Statistics
            marks = Marks.query.filter_by(student_id=student.id, course_id=course.id).first()
            total_marks = marks.total if marks else 0
            
            # Risk Detection Logic
            if attendance_pct < 75 or (marks and marks.total < 40):
                risk_students.append({
                    'name': student.user.name,
                    'course': course.course_name,
                    'attendance': round(attendance_pct, 2),
                    'marks': total_marks,
                    'reason': 'Low Attendance' if attendance_pct < 75 else 'Academic Performance'
                })
    
    return render_template('faculty/notifications.html', risk_students=risk_students)

@faculty.route('/mark_attendance/<int:course_id>', methods=['GET', 'POST'])
@login_required
def mark_attendance(course_id):
    """Core logic for submitting daily attendance checks."""
    course = Course.query.get_or_404(course_id)
    students = Student.query.join(Enrollment).filter(Enrollment.course_id == course_id).all()
    
    if request.method == 'POST':
        date_str = request.form.get('date')
        date_obj = datetime.strptime(date_str, '%Y-%m-%d').date()
        
        for student in students:
            status = request.form.get(f'status_{student.id}')
            
            # Check if attendance record exists for this date, otherwise create new
            attendance = Attendance.query.filter_by(student_id=student.id, course_id=course_id, date=date_obj).first()
            if not attendance:
                attendance = Attendance(student_id=student.id, course_id=course_id, date=date_obj, status=status)
                db.session.add(attendance)
            else:
                attendance.status = status
            
            # Automated Risk Alerts (sent via email)
            total_days = Attendance.query.filter_by(student_id=student.id, course_id=course_id).count()
            present_days = Attendance.query.filter_by(student_id=student.id, course_id=course_id, status='Present').count()
            attendance_pct = (present_days / total_days * 100) if total_days > 0 else 100
            
            if attendance_pct < 75:
                send_risk_alert(student.user.email, student.user.name, course.course_name, 'attendance', attendance_pct)
                
        db.session.commit()
        flash('Attendance updated successfully!')
        return redirect(url_for('faculty.attendance_management'))

    return render_template('mark_attendance.html', course=course, students=students, today=datetime.utcnow().strftime('%Y-%m-%d'))

@faculty.route('/upload_marks/<int:course_id>', methods=['GET', 'POST'])
@login_required
def upload_marks(course_id):
    """Core logic for submitting Internal and External marks."""
    course = Course.query.get_or_404(course_id)
    students = Student.query.join(Enrollment).filter(Enrollment.course_id == course_id).all()

    if request.method == 'POST':
        for student in students:
            internal = float(request.form.get(f'internal_{student.id}', 0))
            external = float(request.form.get(f'external_{student.id}', 0))
            total = internal + external
            
            # Simple Grading System
            grade = 'F'
            if total >= 90: grade = 'O'
            elif total >= 80: grade = 'A+'
            elif total >= 70: grade = 'A'
            elif total >= 60: grade = 'B+'
            elif total >= 50: grade = 'B'
            elif total >= 40: grade = 'E'
            
            marks = Marks.query.filter_by(student_id=student.id, course_id=course_id).first()
            if not marks:
                marks = Marks(student_id=student.id, course_id=course_id, internal=internal, external=external, total=total, grade=grade)
                db.session.add(marks)
            else:
                marks.internal = internal
                marks.external = external
                marks.total = total
                marks.grade = grade
            
            # Alert student if failing
            if total < 40:
                send_risk_alert(student.user.email, student.user.name, course.course_name, 'marks', total)

        db.session.commit()
        flash('Marks recorded successfully!')
        return redirect(url_for('faculty.marks_management'))

    return render_template('upload_marks.html', course=course, students=students)
