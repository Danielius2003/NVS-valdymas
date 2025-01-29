import Import
from fpdf import FPDF

# Create instance of FPDF class
def create_pdf(pdf_file_path, user):

    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)

    # Add a page
    pdf.add_page()

    # Set font (family, style, size)
    pdf.set_font("Arial", style="B", size=16)

    # Add a title
    pdf.cell(200, 10, "Simple PDF with FPDF", ln=True, align="C")

    # Add a line break
    pdf.ln(10)

    # Set font for content
    pdf.set_font("Arial", size=12)

    # Add a paragraph
    pdf.multi_cell(0, 10, f"user name:{user.name_code}")

    # Save the PDF
    pdf.output(pdf_file_path)