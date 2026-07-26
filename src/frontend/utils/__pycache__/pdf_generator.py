from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
import tempfile

styles = getSampleStyleSheet()


def generate_company_report(report):

    temp = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".pdf"
    )

    doc = SimpleDocTemplate(temp.name)

    story = []

    story.append(Paragraph("<b>Nifty100 Financial Report</b>", styles["Title"]))

    story.append(Paragraph(f"Company: {report['company_name']}", styles["Normal"]))
    story.append(Paragraph(f"ROE: {report['roe_percentage']}%", styles["Normal"]))
    story.append(Paragraph(f"ROCE: {report['roce_percentage']}%", styles["Normal"]))
    story.append(Paragraph(f"Book Value: {report['book_value']}", styles["Normal"]))
    story.append(Paragraph(f"Face Value: {report['face_value']}", styles["Normal"]))

    doc.build(story)

    return temp.name