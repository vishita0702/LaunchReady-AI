from io import BytesIO
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def create_pdf(text):

    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    story = []

    for line in text.split("\n"):

        if line.strip() != "":
            story.append(Paragraph(line, styles["BodyText"]))

    doc.build(story)

    buffer.seek(0)

    return buffer