
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]

def generate_pdf_report(filename, assessment):
    path = ROOT / "outputs" / "reports" / filename
    path.parent.mkdir(parents=True, exist_ok=True)
    c = canvas.Canvas(str(path), pagesize=A4)
    width, height = A4
    y = height - 60
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, y, "AI Clinical Decision Support Report")
    y -= 40
    c.setFont("Helvetica", 11)
    for key, value in assessment.items():
        if key == "similar_cases":
            continue
        c.drawString(50, y, f"{key.replace('_', ' ').title()}: {value}")
        y -= 22
    c.drawString(50, y-10, "Disclaimer: This is an educational AI decision support demo, not a medical diagnosis.")
    c.save()
    return path
