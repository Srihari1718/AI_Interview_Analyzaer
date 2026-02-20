"""
Professional PDF Report Generator with Visualizations
"""
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
from datetime import datetime
import os
import json
from typing import Dict, List
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import Rectangle
import io
from PIL import Image as PILImage


def generate_professional_report(
    user_data: Dict,
    interview_data: Dict,
    output_path: str
) -> bool:
    """
    Generate a professional PDF report with visualizations
    
    Args:
        user_data: {'username': str, 'email': str, ...}
        interview_data: {'overall_score': float, 'wpm': float, ...}
        output_path: Where to save the PDF
    
    Returns:
        True if successful
    """
    try:
        doc = SimpleDocTemplate(output_path, pagesize=(8.5*inch, 11*inch))
        story = []
        
        # Setup styles
        styles = getSampleStyleSheet()
        
        # Create custom styles
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#667eea'),
            spaceAfter=30,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#667eea'),
            spaceAfter=12,
            spaceBefore=12,
            fontName='Helvetica-Bold'
        )
        
        normal_style = ParagraphStyle(
            'CustomNormal',
            parent=styles['Normal'],
            fontSize=10,
            alignment=TA_JUSTIFY,
            spaceAfter=8
        )
        
        # --- HEADER SECTION ---
        story.append(Spacer(1, 0.3*inch))
        story.append(Paragraph("AI INTERVIEW ANALYZER", title_style))
        story.append(Paragraph("Professional Interview Report", styles['Normal']))
        story.append(Spacer(1, 0.2*inch))
        
        # --- METADATA ---
        metadata = [
            ["Candidate:", user_data.get('username', 'N/A')],
            ["Email:", user_data.get('email', 'N/A')],
            ["Interview Date:", datetime.now().strftime('%B %d, %Y')],
            ["Report Generated:", datetime.now().strftime('%I:%M %p')],
            ["Interview Type:", interview_data.get('interview_type', 'General').replace('_', ' ').title()]
        ]
        
        metadata_table = Table(metadata, colWidths=[1.5*inch, 4*inch])
        metadata_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#f0f0f0')),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 0), (-1, -1), 8),
            ('GRID', (0, 0), (-1, -1), 1, colors.grey)
        ]))
        
        story.append(metadata_table)
        story.append(Spacer(1, 0.3*inch))
        
        # --- OVERALL SCORE SECTION ---
        overall_score = interview_data.get('overall_score', 0)
        score_color = get_score_color(overall_score)
        
        story.append(Paragraph("Overall Performance Score", heading_style))
        
        # Score visualization
        score_image = create_score_gauge(overall_score)
        story.append(score_image)
        story.append(Spacer(1, 0.2*inch))
        
        # Analysis
        analysis = interview_data.get('analysis', 'No analysis available')
        story.append(Paragraph(f"<b>Analysis:</b> {analysis}", normal_style))
        story.append(Spacer(1, 0.2*inch))
        
        # --- COMPONENT SCORES ---
        story.append(Paragraph("Component Scores Breakdown", heading_style))
        
        component_scores = interview_data.get('component_scores', {})
        component_data = [
            ["Component", "Score", "Rating"]
        ]
        
        for component, score in component_scores.items():
            rating = get_rating(score)
            component_name = component.replace('_', ' ').title()
            component_data.append([
                component_name,
                f"{score:.1f}/100",
                rating
            ])
        
        component_table = Table(component_data, colWidths=[2.5*inch, 1.5*inch, 1.5*inch])
        component_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#667eea')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 9),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 0), (-1, -1), 8),
            ('GRID', (0, 0), (-1, -1), 1, colors.lightgrey),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f9f9f9')])
        ]))
        
        story.append(component_table)
        story.append(Spacer(1, 0.3*inch))
        
        # --- DETAILED METRICS ---
        story.append(Paragraph("Detailed Metrics", heading_style))
        
        metrics_table_data = [["Metric", "Value", "Status"]]
        
        metrics = {
            "Speaking Rate (WPM)": (interview_data.get('wpm', 0), "wpm"),
            "Filler Words": (interview_data.get('filler_count', 0), "count"),
            "Eye Contact": (interview_data.get('eye_contact', 0), "%"),
            "Sentiment": (interview_data.get('sentiment', 0), "score"),
            "Voice Confidence": (interview_data.get('voice_confidence', 0), "score"),
            "Pitch Stability": (interview_data.get('pitch_stability', 0), "score"),
            "Posture Quality": (interview_data.get('posture_score', 0), "score")
        }
        
        for metric, (value, unit) in metrics.items():
            if isinstance(value, float):
                display_value = f"{value:.1f} {unit}"
            else:
                display_value = f"{value} {unit}"
            
            status = get_metric_status(metric, value)
            metrics_table_data.append([metric, display_value, status])
        
        metrics_table = Table(metrics_table_data, colWidths=[2.5*inch, 1.5*inch, 1.5*inch])
        metrics_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#667eea')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 9),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 0), (-1, -1), 8),
            ('GRID', (0, 0), (-1, -1), 1, colors.lightgrey),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f9f9f9')])
        ]))
        
        story.append(metrics_table)
        story.append(PageBreak())
        
        # --- RECOMMENDATIONS ---
        story.append(Spacer(1, 0.2*inch))
        story.append(Paragraph("AI-Generated Recommendations", heading_style))
        
        recommendations = interview_data.get('recommendations', [])
        for i, rec in enumerate(recommendations, 1):
            story.append(Paragraph(f"<b>{i}.</b> {rec}", normal_style))
        
        story.append(Spacer(1, 0.2*inch))
        
        # --- EMOTION ANALYSIS (if available) ---
        if interview_data.get('emotion_timeline'):
            story.append(PageBreak())
            story.append(Paragraph("Emotion Analysis", heading_style))
            
            emotion_dist = interview_data.get('emotion_distribution', {})
            if emotion_dist:
                emotion_image = create_emotion_chart(emotion_dist)
                story.append(emotion_image)
                
                primary_emotion = interview_data.get('primary_emotion', 'Unknown')
                story.append(Paragraph(
                    f"<b>Primary Emotion:</b> {primary_emotion.title()}",
                    normal_style
                ))
        
        # --- FOOTER ---
        story.append(Spacer(1, 0.3*inch))
        story.append(Paragraph(
            "This report is generated by AI Interview Analyzer. © 2024 All Rights Reserved.",
            ParagraphStyle('Footer', parent=styles['Normal'], fontSize=8, alignment=TA_CENTER, textColor=colors.grey)
        ))
        
        # Build PDF
        doc.build(story)
        return True
    
    except Exception as e:
        print(f"Error generating PDF report: {str(e)}")
        return False


def create_score_gauge(score: float) -> Image:
    """Create a visual score gauge"""
    try:
        fig, ax = plt.subplots(figsize=(6, 2), dpi=100)
        
        # Create gauge
        colors_list = ['#dc2626', '#ea580c', '#f59e0b', '#eab308', '#84cc16', '#22c55e']
        ranges = [0, 30, 50, 70, 80, 90, 100]
        
        for i, (start, end, color) in enumerate(zip(ranges[:-1], ranges[1:], colors_list)):
            ax.barh(0, end - start, left=start, height=0.5, color=color, edgecolor='black', linewidth=1)
        
        # Add score marker
        ax.plot([score, score], [-0.3, 0.3], 'k-', linewidth=3)
        ax.text(score, 0.8, f'{score:.1f}', ha='center', fontsize=16, fontweight='bold', color='#667eea')
        
        ax.set_xlim(0, 100)
        ax.set_ylim(-0.5, 1.2)
        ax.set_xticks([0, 20, 40, 60, 80, 100])
        ax.set_yticks([])
        ax.spines['left'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.spines['top'].set_visible(False)
        
        plt.tight_layout()
        
        # Save to bytes
        img_bytes = io.BytesIO()
        plt.savefig(img_bytes, format='png', bbox_inches='tight', dpi=100)
        img_bytes.seek(0)
        plt.close()
        
        return Image(img_bytes, width=5.5*inch, height=1.*inch)
    
    except Exception as e:
        print(f"Error creating score gauge: {str(e)}")
        return Spacer(1, 0.5*inch)


def create_emotion_chart(emotion_distribution: Dict) -> Image:
    """Create emotion distribution pie chart"""
    try:
        fig, ax = plt.subplots(figsize=(5, 4), dpi=100)
        
        emotions = list(emotion_distribution.keys())
        percentages = [emotion_distribution[e] * 100 for e in emotions]
        
        colors_map = {
            'happy': '#22c55e',
            'neutral': '#94a3b8',
            'sad': '#3b82f6',
            'fear': '#f59e0b',
            'angry': '#dc2626',
            'disgust': '#8b5cf6',
            'surprise': '#ec4899'
        }
        
        colors_list = [colors_map.get(e, '#94a3b8') for e in emotions]
        
        wedges, texts, autotexts = ax.pie(
            percentages,
            labels=[e.title() for e in emotions],
            colors=colors_list,
            autopct='%1.1f%%',
            startangle=90
        )
        
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
        
        plt.tight_layout()
        
        img_bytes = io.BytesIO()
        plt.savefig(img_bytes, format='png', bbox_inches='tight', dpi=100)
        img_bytes.seek(0)
        plt.close()
        
        return Image(img_bytes, width=4*inch, height=3*inch)
    
    except Exception as e:
        print(f"Error creating emotion chart: {str(e)}")
        return Spacer(1, 0.5*inch)


def get_score_color(score: float) -> str:
    """Get color based on score"""
    if score >= 85:
        return '#22c55e'  # Green
    elif score >= 70:
        return '#84cc16'  # Light green
    elif score >= 55:
        return '#f59e0b'  # Orange
    else:
        return '#dc2626'  # Red


def get_rating(score: float) -> str:
    """Get rating text based on score"""
    if score >= 90:
        return "Excellent"
    elif score >= 80:
        return "Very Good"
    elif score >= 70:
        return "Good"
    elif score >= 60:
        return "Fair"
    else:
        return "Needs Improvement"


def get_metric_status(metric: str, value: float) -> str:
    """Get status indicator for a metric"""
    if "Filler" in metric:
        return "✅ Good" if value < 5 else "⚠️ High" if value < 10 else "❌ Very High"
    elif "Speaking Rate" in metric:
        return "✅ Good" if 120 <= value <= 160 else "⚠️ Adjust Pace" if value < 120 or value > 180 else "❌ Too Fast/Slow"
    elif "Eye Contact" in metric or "Confidence" in metric or "Stability" in metric or "Posture" in metric:
        return "✅ Excellent" if value >= 80 else "✅ Good" if value >= 60 else "⚠️ Needs Work"
    else:
        return "✅ Good" if value > 0.5 else "⚠️ Needs Improvement"
