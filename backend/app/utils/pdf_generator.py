import io
from typing import List, Dict, Any
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

def generate_expenses_pdf(expenses: List[Dict[str, Any]], month: str, user_name: str) -> io.BytesIO:
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, rightMargin=30, leftMargin=30, topMargin=30, bottomMargin=30)
    story = []
    
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontSize=22,
        textColor=colors.HexColor('#1E293B'),
        spaceAfter=10
    )
    subtitle_style = ParagraphStyle(
        'SubTitle',
        parent=styles['Normal'],
        fontSize=12,
        textColor=colors.HexColor('#64748B'),
        spaceAfter=20
    )
    
    story.append(Paragraph(f"Personal Expense Report - {month}", title_style))
    story.append(Paragraph(f"Generated for: {user_name} | Total Records: {len(expenses)}", subtitle_style))
    story.append(Spacer(1, 10))
    
    # Table data
    data = [["Date", "Category", "Amount ($)", "Notes"]]
    total_sum = 0.0
    for item in expenses:
        amt = float(item.get("amount", 0))
        total_sum += amt
        data.append([
            str(item.get("expense_date", "")),
            str(item.get("category", "")),
            f"${amt:.2f}",
            str(item.get("notes") or "-")
        ])
        
    data.append(["TOTAL", "", f"${total_sum:.2f}", ""])
    
    table = Table(data, colWidths=[90, 100, 100, 250])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4F46E5')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 11),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
        ('BACKGROUND', (0, 1), (-1, -2), colors.HexColor('#F8FAFC')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#E2E8F0')),
        ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
        ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor('#E0E7FF')),
        ('ALIGN', (2, 0), (2, -1), 'RIGHT'),
    ]))
    
    story.append(table)
    doc.build(story)
    buffer.seek(0)
    return buffer
