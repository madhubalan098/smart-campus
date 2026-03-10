"""
PDF Generation Utility
Uses ReportLab to create formatted academic reports for students.
"""

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import io

def generate_student_report(student, attendance_data, marks_overview):
    """Generates a professional academic PDF marksheet for a student."""
    buffer = io.BytesIO()
    p = canvas.Canvas(buffer, pagesize=letter)
    
    # --- Report Header & Student Information ---
    p.setFont("Helvetica-Bold", 18)
    p.drawString(100, 750, "SMART CAMPUS ACADEMIC SYSTEM")
    p.setFont("Helvetica", 14)
    p.drawString(100, 730, f"Student Name: {student.user.name}")
    p.drawString(100, 715, f"Roll Number:  {student.roll_no}")
    p.drawString(100, 700, f"Department:   {student.department}")
    p.drawString(100, 685, f"Academic Year: {student.year}")
    
    # --- Academic Table Initialization ---
    y_position = 630
    p.setFont("Helvetica-Bold", 12)
    p.drawString(100, y_position, "Course Subject")
    p.drawString(250, y_position, "Internal")
    p.drawString(330, y_position, "External")
    p.drawString(410, y_position, "Total")
    p.drawString(490, y_position, "Grade")
    
    # Horizontal separator line
    p.line(100, y_position - 5, 550, y_position - 5)
    
    # --- Populating Data Rows ---
    y_position -= 25
    p.setFont("Helvetica", 11)
    for entry in marks_overview:
        course_name = entry['course']
        marks = entry['marks']
        
        p.drawString(100, y_position, str(course_name))
        if marks:
            p.drawString(250, y_position, str(marks.internal))
            p.drawString(330, y_position, str(marks.external))
            p.drawString(410, y_position, str(marks.total))
            p.setFont("Helvetica-Bold", 11)
            p.drawString(490, y_position, str(marks.grade))
            p.setFont("Helvetica", 11)
        else:
            p.drawString(250, y_position, "Pending Assessment")
            
        y_position -= 20
        # Check for page overflow if report is long (not implemented in this V1)

    # --- Finalize Document ---
    p.showPage()
    p.save()
    
    buffer.seek(0)
    return buffer
