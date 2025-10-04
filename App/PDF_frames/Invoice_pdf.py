import datetime
import os
from fpdf import FPDF

today = datetime.date.today()

def create_invoice_pdf(pdf_file_path, user):

    lithuanian_months = [
        "Sausio", "Vasario", "Kovo", "Balandžio", "Gegužės", "Birželio",
        "Liepos", "Rugpjūčio", "Rugsėjo", "Spalio", "Lapkričio", "Gruodžio"
    ]

    font_path = "Res\Fonts\DejaVuSans.ttf"

    if not os.path.exists(font_path):
        print(f"Font file not found: {font_path}")
    else:
        print(f"Font file found: {font_path}")
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    # Adding DejaVu fonts
    
    pdf.add_font("DejaVu", "", "Res\Fonts\DejaVuSans.ttf", uni=True)
    pdf.add_font("DejaVu", "B", "Res\Fonts\DejaVuSans-Bold.ttf", uni=True)
    pdf.add_font("DejaVu", "I", "Res\Fonts\DejaVuSans-Oblique.ttf", uni=True)

    pdf.set_font("DejaVu", '', 10)

    pdf.cell(0, 10, f"Serija {user.invoice_nr[:9]} Nr. {user.invoice_nr[9:]}", 0, 1, 'C')
    pdf.cell(0, 10, f"{today.year} m. {lithuanian_months[today.month - 1]} {today.day} d.", 0, 1, 'C')

    pdf.ln(10)

    # Seller and Buyer Information
    pdf.set_font('DejaVu', 'B', 12)  # Bold font for header
    pdf.cell(90, 10, "Pardavėjas:", 0, 0)  # Seller header
    pdf.cell(0, 10, "Pirkėjas:", 0, 1)  # Buyer header

    pdf.set_font('DejaVu', '', 12)  # Regular font for buyer's name
    pdf.cell(90, 10, "", 0, 0)  # Empty cell to align buyer's name on the right
    pdf.cell(0, 10, user.name, 0, 1)  # Buyer name on the right

# Set font for seller's information
    pdf.set_font('DejaVu', '', 12)  # Regular font for content

# Seller Information
    pdf.cell(90, 10, "Capital Badminton Club VŠĮ", 0, 1)  # Seller name
    pdf.cell(90, 10, "Įm.k.: 301806862", 0, 1)  # Seller company number
    pdf.cell(90, 10, "Kaštonų g. 5 - 12 Vilnius", 0, 1)  # Seller address
    pdf.cell(90, 10, "A.s. LT722140030002649070", 0, 1)  # Seller account number
    pdf.cell(90, 10, "Luminor", 0, 1)  # Seller bank name
    pdf.cell(90, 10, "SWIFT: NDEALT2X", 0, 1)  # Seller SWIFT code
    pdf.cell(90, 10, "Registro tvarkytojas: Valstybės Įmonė Registrų Centras", 0, 1)  # Seller registry


# Add a line break after the tables

    pdf.ln(10)
    pdf.cell(0, 10, f"Apmokėti iki {today + datetime.timedelta(days=7)}", 0, 1)

    pdf.ln(10)

    # Invoice Table
    pdf.set_font('DejaVu', 'B', 8)  # Use bold Unicode font for table header
    col_width = pdf.w / 7.5
    th = pdf.font_size * 2

    pdf.cell(col_width * 0.5, th, "Eil. Nr.", border=1)
    pdf.cell(col_width * 0.5, th, "Kodas", border=1)
    pdf.cell(col_width * 3, th, "Pavadinimas", border=1)
    pdf.cell(col_width * 0.75, th, "Mato vnt.", border=1)
    pdf.cell(col_width * 0.75, th, "Kiekis", border=1)
    pdf.cell(col_width * 0.75, th, "Kaina Eur", border=1)
    pdf.cell(col_width * 0.75, th, "Suma Eur", border=1)
    pdf.ln(th)

    pdf.set_font('DejaVu', '', 10)  # Use regular Unicode font for table content
    pdf.cell(col_width * 0.5, th, "1", border=1)
    pdf.cell(col_width * 0.5, th, "111", border=1)

    #pdf.cell(col_width * 3, th, user.pay_for, border=1)
    x_before = pdf.get_x()
    y_before = pdf.get_y()

    pdf.multi_cell(col_width * 3, th, user.for_what, border=1)
    x_after = pdf.get_x()
    y_after = pdf.get_y()
    pdf.set_xy(x_before + col_width * 3, y_before)
    cell_height = y_after - y_before

    #th = y_after - y_before

    pdf.cell(col_width * 0.75, cell_height, "Vnt.", border=1)
    pdf.cell(col_width * 0.75, cell_height, "1.00", border=1)
    pdf.cell(col_width * 0.75, cell_height, str(user.price), border=1)
    pdf.cell(col_width * 0.75, cell_height, str(user.price), border=1)
    pdf.ln(cell_height)

    pdf.ln(10)

    sum_in_words_col_width = len(user.sum_in_words)

    # Price Table
    pdf.set_font('DejaVu', 'B', 10)  # Header for Price Table
    pdf.cell(col_width * 2, th, "Bendra suma žodžiais:", border=1)
    pdf.cell(sum_in_words_col_width * 2.2, th, user.sum_in_words, border=1)
    pdf.ln(th)

    pdf.cell(col_width * 2, th, "Iš viso Eur:", border=1)
    pdf.cell(col_width * 3, th, str(float(user.price)) + "", border=1)
    pdf.ln(th)

    pdf.cell(col_width * 2, th, "Bendra suma Eur:", border=1)
    pdf.cell(col_width * 3, th, str(float(user.price)) + "", border=1)
    pdf.ln(th)

    pdf.ln(10)

    # Signatures
    pdf.set_font('DejaVu', '', 12)  # Use regular Unicode font for signatures
    pdf.cell(0, 10, "Sąskaitą išrašė, prekes išdavė:         ______ ______________________________________", 0, 1)
    pdf.set_font('DejaVu', '', 8)
    pdf.cell(0, 10, "                                                                                                       (pareigos, vardas, pavardė, parašas)", 0, 1)
    pdf.set_font('DejaVu', '', 12)
    pdf.cell(0, 10, "Sąskaitą gavo, prekes priėmė:           ______ ______________________________________", 0, 1)
    pdf.set_font('DejaVu', '', 8)
    pdf.cell(0, 10, "                                                                                                       (pareigos, vardas, pavardė, parašas)", 0, 1)

    # Save the PDF
    pdf.output(pdf_file_path)
    print(f"PDF created successfully: {pdf_file_path}")