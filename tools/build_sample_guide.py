"""Build the illustrative download using ReportLab available in the authoring environment.

The website itself needs only a static HTTP server; this is an authoring tool.
"""
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable

root = Path(__file__).resolve().parents[1]
target = root / 'prototype/assets/sample-guide.pdf'
target.parent.mkdir(parents=True, exist_ok=True)
ink = colors.HexColor('#0b1f19')
green = colors.HexColor('#14543d')
body = ParagraphStyle('Body', fontName='Helvetica', fontSize=12, leading=19,
                      textColor=ink, spaceAfter=14, alignment=TA_LEFT)
heading = ParagraphStyle('Heading', parent=body, fontName='Helvetica-Bold',
                         fontSize=16, leading=22, textColor=green, spaceBefore=12)
title = ParagraphStyle('Title', parent=heading, fontSize=28, leading=34, spaceAfter=14)
document = SimpleDocTemplate(str(target), pagesize=A4, rightMargin=48, leftMargin=48,
                             topMargin=44, bottomMargin=44,
                             title='Resident service guide - sample',
                             author='COSC 435 coursework prototype')
story = [
    Paragraph('COSC 435 coursework prototype', heading),
    Paragraph('Resident service guide', title),
    Paragraph('<b>Sample document - not an official county publication.</b><br/>Published 9 December 2026.', body),
    HRFlowable(width='100%', thickness=1, color=colors.HexColor('#bfc9c2')),
    Spacer(1, 12),
    Paragraph('1. Find information', heading),
    Paragraph('Search the prototype for a service, notice or document, or use the navigation links. The sample catalog is educational content.', body),
    Paragraph('2. Check the details', heading),
    Paragraph('Read the dates, requirements and source before acting. All opportunity listings in the prototype are fictional. They are not real vacancies, tenders or invitations.', body),
    Paragraph('3. Get help', heading),
    Paragraph('Visit <link href="https://kiambu.go.ke/" color="#14543d"><u>kiambu.go.ke</u></link> for current official contact details and live services. No response times, fees or eligibility rules are promised by this sample.', body),
    Paragraph('4. Protect your information', heading),
    Paragraph('Use fictional details in demonstrations. The homepage has no account, tracking or report submission. Search queries are matched locally against sample content.', body),
    Spacer(1, 12),
    Paragraph('The website includes an HTML summary as the primary reading version. This PDF is an illustrative download and has not been certified as a fully accessible PDF.', body),
]
document.build(story)
print(f'{target}: {target.stat().st_size} bytes')
