from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
import tempfile


def create_pdf(title, content):
    styles = getSampleStyleSheet()

    temp = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")

    doc = SimpleDocTemplate(temp.name)

    story = []

    story.append(Paragraph(f"<b>{title}</b>", styles["Title"]))

    story.append(Paragraph("<br/>", styles["Normal"]))

    for line in content.split("\n"):
        story.append(Paragraph(line, styles["BodyText"]))

    doc.build(story)

    return temp.name