from fpdf import FPDF

name = input("Name: ")

class PDF(FPDF):
    def header(self):
        self.set_font("helvetica", style="B", size=30)
        self.set_text_color(0, 0, 0)
        self.cell(0, 10, "CS50 Shirtificate", align="C")

    def footer(self):
        pass

pdf = PDF(orientation="P", unit="mm", format="A4")

pdf.add_page()

pdf.set_font("helvetica", size=16)
pdf.set_text_color(255, 255, 255)

pdf.image("shirtificate.png", x=30, y=30, w=150)
pdf.set_xy(0, 80)

pdf.cell(0, 10, f"{name} took CS50", align="C")

# Output the PDF to a file
pdf.output("shirtificate.pdf")

