"""
Student Module: Smart Campus management
Handles Student-specific reports, including Academic performance and Attendance records.
"""

from flask import Blueprint, render_template, redirect, url_for
from flask_login import login_required, current_user
from models import Student, Attendance, Marks, Enrollment, Course

student = Blueprint('student', __name__)

@student.route('/dashboard')
@login_required
def dashboard():
    """Main landing page for students showing portal links."""
    student_profile = current_user.student_profile
    enrollment_count = Enrollment.query.filter_by(student_id=student_profile.id).count()
    return render_template('dashboard_student.html', enrollment_count=enrollment_count)

@student.route('/attendance_report')
@login_required
def attendance_report():
    """Generates a personal attendance report with eligibility status."""
    student_profile = current_user.student_profile
    enrollments = Enrollment.query.filter_by(student_id=student_profile.id).all()
    attendance_data = []

    for enrollment in enrollments:
        # Fetching specific statistics for current student/course
        total = Attendance.query.filter_by(student_id=student_profile.id, course_id=enrollment.course_id).count()
        present = Attendance.query.filter_by(student_id=student_profile.id, course_id=enrollment.course_id, status='Present').count()
        pct = (present / total * 100) if total > 0 else 100
        
        attendance_data.append({
            'course': enrollment.course.course_name,
            'total': total,
            'present': present,
            'percentage': round(pct, 2),
            'status': 'Eligible' if pct >= 75 else 'Warning'
        })
    return render_template('student/attendance_report.html', attendance_data=attendance_data)

@student.route('/academic_report')
@login_required
def academic_report():
    """Generates a personal marksheet-style academic report."""
    student_profile = current_user.student_profile
    enrollments = Enrollment.query.filter_by(student_id=student_profile.id).all()
    marks_data = []

    for enrollment in enrollments:
        # Join internal/external marks for the student
        marks = Marks.query.filter_by(student_id=student_profile.id, course_id=enrollment.course_id).first()
        marks_data.append({
            'course': enrollment.course.course_name,
            'marks': marks
        })
    return render_template('student/academic_report.html', marks_data=marks_data)
