import os
from fpdf import FPDF

def create_pdf(pdf_file_path, user):

    font_path = os.path.join(os.getcwd(), "App\Fonts\DejaVuSans.ttf")

    if not os.path.exists(font_path):
        print(f"Font file not found: {font_path}")
    else:
        print(f"Font file found: {font_path}")
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    # Adding DejaVu fonts
    font_dir = os.path.join(os.getcwd(), "App\Fonts")
    pdf.add_font("DejaVu", "", os.path.join(font_dir, "DejaVuSans.ttf"), uni=True)
    pdf.add_font("DejaVu", "B", os.path.join(font_dir, "DejaVuSans-Bold.ttf"), uni=True)
    pdf.add_font("DejaVu", "I", os.path.join(font_dir, "DejaVuSans-Oblique.ttf"), uni=True)



    pdf.set_font("DejaVu", '', 10)

    # Header
    pdf.set_font('DejaVu', 'B', 12)
    pdf.cell(0, 10, "MOKYMO SUTARTIS DĖL NEFORMALIOJO VAIKŲ ŠVIETIMO", 0, 1, 'C')
    pdf.ln(5)

    # Footer
    def footer():
        pdf.set_y(-15)
        pdf.set_font("DejaVu", '', 10)
        pdf.cell(0, 10, f'Page {pdf.page_no()}', 0, 0, 'C')

    pdf.footer = footer  # Assign the footer method

    # Section Title Function
    def section_title(title):
        pdf.set_font("DejaVu", 'B', 11)
        pdf.cell(0, 10, title, ln=True, align='L')
        pdf.ln(3)

    # Section Body Function
    def section_body(text):
        pdf.set_font("DejaVu", '', 10)
        pdf.multi_cell(0, 6, text)
        pdf.ln(3)

    # Add Table Function
    def add_table(table_data):
        pdf.set_font("DejaVu", '', 10)
        col_width = pdf.w / 2 - 10
        row_height = 7
        for row in table_data:
            pdf.cell(col_width, row_height, row[0], border=1)
            pdf.cell(col_width, row_height, row[1], border=1)
            pdf.ln(row_height)

    # Contract Title
    section_title("Neformaliojo vaikų švietimo programų finansavimo ir administravimo tvarkos aprašo 4 priedas")
    section_body("(Pavyzdinė mokymo sutarties dėl neformaliojo vaikų švietimo forma)")

    section_title("MOKYMO SUTARTIS DĖL NEFORMALIOJO VAIKŲ ŠVIETIMO")
    section_title(user.date)

    # Section I: Object of Agreement
    section_title("I. Sutarties objektas")
    section_body("Ugdymas pagal NVŠ teikėjo vykdomą NVŠ programą - Badmintono ugdymo programa (5-8 klasė).\nProgramos vykdymo laikotarpis: 2024-09-01 – 2025-09-01.")

    # Section II: Obligations of the Parties
    section_title("II. Šalių įsipareigojimai")
    section_body("NVŠ gavėjas įsipareigoja:\n - Sumokėti ugdymo mėnesinį mokestį.\n - Reguliariai lankyti užsiėmimus.\n - Bendradarbiauti su NVŠ teikėju.\n - Laikytis NVŠ teikėjo nustatytų taisyklių.\n - Atlyginti žalą, jei mokinys nesilaiko taisyklių.")

    section_body("NVŠ teikėjas įsipareigoja:\n - Užtikrinti kokybišką NVŠ programos vykdymą.\n - Sudaryti saugias ugdymo sąlygas.\n - Užtikrinti, kad programa vykdoma kvalifikuotų mokytojų.\n - Tvarkyti asmens duomenis pagal BDAR.")

    # Adding the table
    section_title("VI. Sutarties šalių rekvizitai ir parašai")
    table_data = [
        ("Mokinio vardas, pavardė", "Juridinio asmens pavadinimas arba NVŠ teikėjo vardas, pavardė"),
        ("", "VŠĮ Capital Badminton Club"),
        ("Mokinio atstovo vardas, pavardė (jeigu taikoma)", "Juridinio asmens kodas (jei taikoma)"),
        ("", "301806862"),
        ("Gyvenamosios vietos adresas", "Adresas"),
        ("", "Kaštonų 5-12, Vilnius"),
        ("Pašto kodas", "Pašto kodas"),
        ("", "LT-01107"),
        ("Telefonas", "Telefonas"),
        ("", "869960684"),
        ("El. paštas", "El. paštas"),
        ("", "Cbc.vilnius@gmail.com"),
    ]
    add_table(table_data)

    # Adding signature section
    pdf.ln(10)
    pdf.set_font("DejaVu", '', 10)
    pdf.cell(95, 5, "NVŠ gavėjas", ln=0)
    pdf.cell(95, 5, "NVŠ teikėjas", ln=1)
    pdf.ln(5)
    pdf.cell(95, 5, "Mokinys arba mokinio atstovas", ln=0)
    pdf.cell(95, 5, "NVŠ teikėjas arba jo atstovas", ln=1)
    pdf.ln(5)
    pdf.cell(95, 10, "_________________________", ln=0)
    pdf.cell(95, 10, "_________________________", ln=1)
    pdf.cell(95, 5, "(parašas)", ln=0)
    pdf.cell(95, 5, "(parašas)", ln=1)

    pdf.ln(10)
    pdf.multi_cell(0, 5, "Jeigu sutartį pasirašė mokinys nuo 14 iki 18 metų:")
    pdf.ln(5)
    pdf.multi_cell(0, 5, "Sutinku, kad mano sūnus / dukra / globotinis (-ė) dalyvautų NVŠ teikėjo vykdomoje NVŠ programoje ir pasirašytų Sutartį.")
    pdf.ln(5)
    pdf.cell(70, 5, "(vieno iš tėvų / globėjų vardas, pavardė)")
    pdf.ln(8)
    pdf.cell(70, 5, "_________________________")
    pdf.ln(5)
    pdf.cell(70, 5, "(parašas)")

    # Save the PDF
    pdf.output(pdf_file_path)
