# backend/utils/pdf_report.py

from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf(report_path, data):
    doc = SimpleDocTemplate(report_path)
    styles = getSampleStyleSheet()
    elements = []
    
    elements.append(Paragraph(f"Final Score: {data['score']}", styles['Normal']))
    elements.append(Paragraph(f"WPM: {data['wpm']}", styles['Normal']))
    elements.append(Paragraph(f"Eye Contact: {data['eye_contact']}%", styles['Normal']))
    
    doc.build(elements)
