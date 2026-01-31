import os
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORT_DIR = os.path.join(BASE_DIR, "reports")

txt_report = os.path.join(REPORT_DIR, "final_audit_report.txt")
pdf_report = os.path.join(REPORT_DIR, "final_audit_report.pdf")

def generate_pdf():
    if not os.path.exists(txt_report):
        print("[-] Text report not found. Generate TXT report first.")
        return

    c = canvas.Canvas(pdf_report, pagesize=A4)
    width, height = A4

    x_margin = 40
    y_position = height - 40

    c.setFont("Courier", 9)

    with open(txt_report, "r") as file:
        for line in file:
            if y_position <= 40:
                c.showPage()
                c.setFont("Courier", 9)
                y_position = height - 40

            c.drawString(x_margin, y_position, line.strip())
            y_position -= 12

    c.save()
    print("[+] PDF audit report generated successfully")

if __name__ == "__main__":
    generate_pdf()
