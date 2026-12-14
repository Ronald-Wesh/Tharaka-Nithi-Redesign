"""Build the concise lecturer handout with existing ReportLab and local fonts."""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'output/pdf/kiambu-redesign-lecturer-handout.pdf'
OUT.parent.mkdir(parents=True, exist_ok=True)
FONTS = Path('/usr/share/fonts/truetype/dejavu')
pdfmetrics.registerFont(TTFont('Handout', str(FONTS / 'DejaVuSans.ttf')))
pdfmetrics.registerFont(TTFont('Handout-Bold', str(FONTS / 'DejaVuSans-Bold.ttf')))
pdfmetrics.registerFontFamily('Handout', normal='Handout', bold='Handout-Bold',
                            italic='Handout', boldItalic='Handout-Bold')
GREEN = colors.HexColor('#14543d')
INK = colors.HexColor('#0b1f19')
MUTED = colors.HexColor('#404944')
BORDER = colors.HexColor('#bfc9c2')
WIDTH, HEIGHT = A4
CONTENT = WIDTH - 100
styles = {
    'title': ParagraphStyle('Title', fontName='Handout-Bold', fontSize=21, leading=27,
                           textColor=GREEN, spaceAfter=5),
    'meta': ParagraphStyle('Meta', fontName='Handout', fontSize=9.5, leading=13.5,
                          textColor=MUTED, spaceAfter=10),
    'body': ParagraphStyle('Body', fontName='Handout', fontSize=11.2, leading=15.6,
                          textColor=INK, spaceAfter=7),
    'heading': ParagraphStyle('Heading', fontName='Handout-Bold', fontSize=12.5,
                             leading=17, textColor=GREEN, spaceBefore=8, spaceAfter=5),
    'cell': ParagraphStyle('Cell', fontName='Handout', fontSize=10.9, leading=15.2,
                          textColor=INK),
    'tablehead': ParagraphStyle('TableHead', fontName='Handout-Bold', fontSize=11,
                               leading=15, textColor=colors.white),
    'note': ParagraphStyle('Note', fontName='Handout', fontSize=9.3, leading=13,
                          textColor=MUTED, spaceAfter=5),
}


def p(text, style='body'):
    return Paragraph(text, styles[style])


story = [
    p('Kiambu County Website Redesign', 'title'),
    p('COSC 435 | CAT 1: Individual Assignment | Prepared by Ronald | 14 December 2026', 'meta'),
    p('<b>Selected interface:</b> Kiambu County Government homepage.'),
    p('<b>Objective:</b> Make citizen services, notices and documents easier to find, read and use.'),
    p('<b>Method:</b> Select an interface, identify problems, recommend changes and build a prototype.', 'note'),
    p('Problems and improvements', 'heading'),
]

changes = [
    ('<b>Images:</b> Many large images appeared near the top.',
     'Removed the large photo section. Search and citizen actions now appear first, making services more visible.'),
    ('<b>Service links:</b> Department links were in the top menu and the "Our Departments" section further down.',
     'Placed "Find a county service" directly below search, near the top. Health, education and water links are grouped here.'),
    ('<b>Text size:</b> Some dates and action labels were small.',
     'Used 18px main text, at least 16px supporting text, and bold headings and buttons to improve readability.'),
    ('<b>Search:</b> The field relied on a placeholder rather than a clear label.',
     'Added a permanent label and visible Search button. Queries open the original county search results.'),
    ('<b>Navigation:</b> The mobile menu was an icon without normal button behavior.',
     'Added a named Menu button, visible keyboard focus and a skip-to-content link for easier keyboard use.'),
    ('<b>Dates:</b> Two tender listings had no closing-date value.',
     'Retained supplied dates and original PDF links. Missing closing dates are clearly marked instead of invented.'),
    ('<b>Documents:</b> File information needed a clearer presentation.',
     'Made original document titles clear, clickable PDF links. Tenders, notices and jobs are grouped together near the top.'),
]
rows = [[p('ORIGINAL: PROBLEM / AREA', 'tablehead'), p('REDESIGN: CHANGE AND BENEFIT', 'tablehead')]]
rows.extend([p(a, 'cell'), p(b, 'cell')] for a, b in changes)
table = Table(rows, colWidths=[176, CONTENT - 176], hAlign='LEFT')
table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), GREEN),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f1f8f4')]),
    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ('LINEBELOW', (0, 0), (-1, -1), 0.5, BORDER),
    ('LEFTPADDING', (0, 0), (-1, -1), 9),
    ('RIGHTPADDING', (0, 0), (-1, -1), 9),
    ('TOPPADDING', (0, 0), (-1, -1), 7),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 7),
]))
story.append(table)
story.extend([
    p('Prototype demonstration', 'heading'),
    p('<b>1.</b> Compare the original homepage with the redesign. '
      '<b>2.</b> Search for "tenders". '
      '<b>3.</b> Open the Finance Act PDF. '
      '<b>4.</b> Open a news story or department page. '
      '<b>5.</b> Narrow the window and demonstrate the mobile Menu.', 'note'),
    p('<b>Current scope:</b> Only the homepage is redesigned. Original pages and PDFs open on the county website. '
      'Newsletter subscription continues on the official form. Copied homepage content is not automatically updated.', 'note'),
    p('<b>Original:</b> <link href="https://kiambu.go.ke/" color="#14543d">kiambu.go.ke</link>'
      ' &nbsp; | &nbsp; <b>Local prototype:</b> '
      '<link href="http://127.0.0.1:8000/" color="#14543d">http://127.0.0.1:8000/</link>', 'note'),
    p('Evidence: supplied homepage HTML and live homepage checked on 14 December 2026. '
      'The comparison covers the reviewed homepage, not every page of the live website.', 'note'),
])


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont('Handout', 8)
    canvas.setFillColor(MUTED)
    canvas.drawString(50, 24, 'COSC 435 CAT 1 | Kiambu County homepage redesign')
    canvas.drawRightString(WIDTH - 50, 24, str(doc.page))
    canvas.restoreState()


doc = SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=44, rightMargin=44,
                        topMargin=36, bottomMargin=39,
                        title='Kiambu County Website Redesign - Lecturer Handout',
                        author='Ronald - COSC 435 CAT 1')
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(OUT)
print(f'{OUT.stat().st_size:,} bytes')
