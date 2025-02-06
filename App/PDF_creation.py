import os
from fpdf import FPDF

def create_pdf(pdf_file_path, user):

    font_path = os.path.join(os.getcwd(), "Res\Fonts\DejaVuSans.ttf")

    if not os.path.exists(font_path):
        print(f"Font file not found: {font_path}")
    else:
        print(f"Font file found: {font_path}")
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    # Adding DejaVu fonts
    font_dir = os.path.join(os.getcwd(), "")
    pdf.add_font("DejaVu", "", os.path.join(font_dir, "Res\Fonts\DejaVuSans.ttf"))
    pdf.add_font("DejaVu", "B", os.path.join(font_dir, "Res\Fonts\DejaVuSans-Bold.ttf"))
    pdf.add_font("DejaVu", "I", os.path.join(font_dir, "Res\Fonts\DejaVuSans-Oblique.ttf"))

    pdf.set_font("DejaVu", '', 10)

    # Footer
    def footer():
        pdf.set_y(-15)
        pdf.set_font("DejaVu", '', 10)
        pdf.cell(0, 10, f'Page {pdf.page_no()}', 0, 0, 'C')

    pdf.footer = footer  # Assign the footer method

    # Section Title Function
    def section_title(title, height):
        pdf.ln(3)
        pdf.set_font("DejaVu", 'B', height)
        pdf.cell(0, 10, title, ln=True, align='C')

    # Section Body Function
    def section_body(text):
        pdf.ln(3)
        pdf.set_font("DejaVu", '', 10)
        pdf.multi_cell(0, 6, text)

    def small_brackets(text):
        pdf.set_x(10)
        pdf.set_font("DejaVu", 'I', 8)
        pdf.cell(0, 10, text, ln=True, align='C')

    # Add Table Function
    def add_table(table_data):
        pdf.set_font("DejaVu", '', 9)
        col_width_R = pdf.w / 2 - 16
        col_width_L = pdf.w / 2
        row_height = 7
        for row in table_data:
            pdf.cell(col_width_L, row_height, row[0], border=1)
            pdf.cell(col_width_R, row_height, row[1], border=1)
            pdf.ln(row_height)

    # Contract Title
    pdf.set_font("DejaVu", 'B', 9)
    pdf.multi_cell(w=0, h=10, txt="Neformaliojo vaikų švietimo programų finansavimo ir administravimo tvarkos aprašo 4 priedas", align='R')
    pdf.ln(3)
    pdf.set_font("DejaVu", 'I', 9)
    pdf.cell(w=0, h=10, txt="(Pavyzdinė mokymo sutarties dėl neformaliojo vaikų švietimo forma)", align='C')
    pdf.ln(5)
    section_title("MOKYMO SUTARTIS DĖL NEFORMALIOJO VAIKŲ ŠVIETIMO", 14)
    section_title(f"{user.date}NR.", 12)
    section_title("Vilnius", 12)

    pdf.ln(5)
    small_brackets("(sudarymo vieta)")

    #STUDENT INFO
    pdf.ln(5)
    pdf.set_font("DejaVu", '', 10)
    pdf.cell(0, 0, f"{user.name} {user.code} (toliau - Mokinys)", align='C')
    small_brackets("(mokinio vardas, pavardė, asmens kodas)")
    pdf.set_font("DejaVu", '', 10)
    pdf.cell(0, 0, f"atstovaujamas (-a) {user.parents_name}", align='C')
    small_brackets("(vieno iš tėvų (globėjų, rūpintojų) vardas, pavardė)")

    section_body('''veikdamas (-a) išimtinai vaiko interesais (toliau – NVŠ gavėjas), ir 
        neformaliojo vaikų švietimo (toliau – NVŠ) teikėjas VŠĮ Capital Badminton Club (įm.k. 
        301806862) ,  
        (NVŠ teikėjo pavadinimas, juridinio asmens kodas (kai NVŠ teikėjas yra fizinis asmuo – vardas ir pavardė) 
        atstovaujamas (-a)  prezidentės Aurelijos Pakšytės,  
        (NVŠ teikėjo atstovo vardas, pavardė, juridinio asmens kodas)2
        veikiančio pagal įstatus   
        (atstovavimo pagrindas) 
        (toliau – NVŠ teikėjas), toliau kartu vadinami (-os) Šalimis, o kiekvienas (-a) atskirai – Šalimi, 
        vadovaudamosios Lietuvos Respublikos švietimo įstatymo 45 straipsnio 1 dalimi ir 
        Neformaliojo vaikų švietimo programų finansavimo ir administravimo tvarkos aprašo, 
        patvirtinto Lietuvos Respublikos švietimo, mokslo ir sporto ministro 2022 m. sausio 10 d. 
        įsakymu Nr. V-46 „Dėl Neformaliojo vaikų švietimo programų finansavimo ir administravimo 
        tvarkos aprašo patvirtinimo“ (toliau – Aprašas), 39.1 papunkčiu, sudaro šią Mokymo sutartį dėl 
        neformaliojo vaikų švietimo (toliau – Sutartis).''')

    # Section I: Object of Agreement
    section_title("I. Sutarties objektas", 14)
    section_body("           1. Ugdymas pagal NVŠ teikėjo vykdomą NVŠ programą")
    pdf.set_x(10)
    pdf.cell(0, 10, user.program, align='C')
    pdf.ln(5)
    small_brackets("(NVŠ programos pavadinimas, kodas Neformaliojo švietimo programų registre) ")
    section_body("toliau – NVŠ programa) teikiamas nuo Sutarties pasirašymo dienos iki 2025 m rugsėjo mėn. 01 d. ")

    # Section II: Obligations of the Parties
    section_title("II. Šalių įsipareigojimai", 14)
    section_body('''             2. NVŠ gavėjas įsipareigoja:
                 2.1. sumokėti ugdymo pagal NVŠ programą mėnesinį mokestį, nurodytą Sutarties 
III skyriuje; 
                 2.2. punktualiai ir reguliariai lankyti pagal NVŠ programą vykdomus užsiėmimus;
                 2.3. bendradarbiauti su NVŠ teikėju, sprendžiant su NVŠ programos vykdymu 
    susijusius klausimus; 
                 2.4. laikytis NVŠ teikėjo nustatytos tvarkos ir negadinti materialaus turto, naudojamo 
    užsiėmimų metu;  
                 2.5. įstatymų nustatyta tvarka NVŠ teikėjui ar tretiesiems asmenims atlyginti žalą, 
    padarytą Mokinio, užsiėmimų metu nesilaikiusio Sutarties 2.4 papunktyje nustatytų taisyklių; 
                 2.6. informuoti NVŠ teikėją apie Mokinio sveikatos sutrikimus ugdymo pritaikymo 
    tikslais; 
                 2.7. laikytis valstybės lygio ekstremaliosios situacijos operacijų vadovo sprendimų ir 
    rekomendacijų dėl NVŠ organizavimo būtinųjų sąlygų; 
                 2.8. vienašališkai nutraukti Sutartį, jei nesutinka dalyvauti NVŠ programoje, kurios 
    vykdymo būdas pasikeitė dėl karantino, ekstremalios situacijos, ekstremalaus įvykio ar įvykio 
    (ekstremali temperatūra, gaisras, potvynis, pūga ir kt.), keliančio pavojų Mokinio sveikatai ir 
    gyvybei valstybės ir (ar) savivaldybės lygiu;  
                 2.9. nutraukti Sutartį, jei vaikas nelankys NVŠ programos; 
                 2.l0. Paslaugos gavėjas sutinka dalyvauti NVŠ programoje, jeigu karantino, 
    ekstremalios situacįos, ekstremalaus įvykio ar įvykio (ekstremali temperahira, gaisras, 
    potvynis, pūga ir kt.), keliančio pavojų mokinių sveikatai ir gyvybei laikotarpiu ji būtų 
    vykdoma nuotoliniu būdu.''')
    small_brackets("(NVŠ teikėjas įrašo kitus NVŠ gavėjo įsipareigojimus) ")

    section_body('''             3. NVŠ teikėjas įsipareigoja:
                 3.1. užtikrinti kokybišką NVŠ programos vykdymą ir ją pabaigti pasirodymu 
    baigiamajame grupės sezono turnyre ir programos aptarimu;; 
    (programos baigimo forma) 
                 3.2. mažinti ugdymo pagal NVŠ programą mėnesinį mokestį valstybės biudžeto ar ES 
    struktūrinių fondų lėšomis apmokamu NVŠ lėšų dydžiu vienam mokiniui (toliau – NVŠ 
    krepšelis); 
                 3.3. užtikrinti, kad NVŠ programa bus vykdoma saugiose, ugdymui pagal NVŠ 
    programą pritaikytose aplinkose ir nekels grėsmės mokinių sveikatai, viešajai tvarkai ar bet 
    kokiomis formomis, metodais ir būdais nepažeis Lietuvos Respublikos įstatymų ir kitų teisės 
    aktų; 
                 3.4. užtikrinti, kad NVŠ programa būtų įgyvendinama, taikant tam būtiną įrangą ir 
    priemones; 
                 3.5. užtikrinti, kad NVŠ programa bus vykdoma Švietimo įstatyme nustatytus 
    reikalavimus atitinkančių neformaliojo švietimo mokytojų; 
                 3.6. tvarkyti Sutartyje pateiktus asmens duomenis, laikantis 2016 m. balandžio 27 d. 
    Europos Parlamento ir Tarybos reglamento (ES) 2016/679 dėl fizinių asmenų apsaugos tvarkant 
    asmens duomenis ir dėl laisvo tokių duomenų judėjimo ir kuriuo panaikinama Direktyva 
    95/46/EB (Bendrasis duomenų apsaugos reglamentas), Lietuvos Respublikos asmens duomenų 
    teisinės apsaugos įstatymo ir kitų teisės aktų, reglamentuojančių asmens duomenų teisinę 
    apsaugą, veiklos administravimo ir sutartinių įsipareigojimų, susijusių su NVŠ programos 
    vykdymo ir finansavimo tikslais;  
                 3.7. per 5 (penkias) darbo dienas nuo Sutarties pasirašymo dienos įregistruoti Mokinį 
    Mokinių registre, o nutraukus Sutartį – per 3 (tris) darbo dienas nuo Sutarties nutraukimo jį 
    išregistruoti;  
                 3.8. informuoti NVŠ gavėją, kad Mokinių registre nurodyta informacija apie Mokinio 
    specialiuosius ugdymosi poreikius bus naudojama tik ugdymo pritaikymo ir mokesčio už NVŠ 
    programą dydžio mažinimo tikslais; 
                 3.9. informuoti NVŠ gavėją apie NVŠ programos vykdymo būdo pakeitimą dėl 
    valstybės ir (ar) savivaldybės lygmens  karantino, ekstremalios situacijos, ekstremalaus įvykio 
    ar įvykio (ekstremali temperatūra, gaisras, potvynis, pūga ir kt.), keliančio pavojų mokinių 
    sveikatai ir gyvybei; 
                 3.10. informuoti apie aktualius valstybės lygio ekstremaliosios situacijos operacijų 
    vadovo sprendimus ir rekomendacijas dėl NVŠ organizavimo būtinųjų sąlygų, dėl asmenų 
    srautų valdymo, saugaus atstumo laikymosi, visuomenės sveikatos saugos, higienos, asmenų 
    aprūpinimo būtinosiomis asmeninėmis apsaugos priemonėmis ir jų laikytis; 
                 3.11. nedelsiant informuoti NVŠ gavėją, jei jam neskirtos Sutarties 5 punkte numatytos 
    valstybės biudžeto ar Europos Sąjugos investicinių fondų ir bendrojo finansavimo lėšos (toliau – ES fondų lėšos); ''')

    section_title("III. Mokestis už ugdymą pagal NVŠ programą ir atsiskaitymo tvarka", 14)
    #III
    section_body(f"           4. Mokestis už Mokinio ugdymą pagal NVŠ programą vienam mėnesiui (toliau – Mokestis) yra {user.price4} ({user.price4_in_words}) Eur.")
    small_brackets("(suma skaičiais ir žodžiais)")
    
    section_body(f"           5. NVŠ krepšelio dydis, apmokamas iš valstybės biudžeto lėšų ir (arba) ES fondų lėšomis, sudaro {user.price5} ({user.price5_in_words}) Eur. ")
    small_brackets("(suma skaičiais ir žodžiais)")
    
    section_body('''         6. Sutarties 4 punkte nustatytas Mokestis yra mažinamas: 
                 6.1. vienu NVŠ krepšelio dydžiu Mokiniui, išskyrus Mokinius, turinčius Mokinių 
    registre nurodytų vidutinių, didelių ir labai didelių specialiųjų ugdymosi poreikių;  
                 6.2. dviem NVŠ krepšelio dydžiais Mokiniui, turinčiam Mokinių registre nurodytų 
    vidutinių, didelių ir labai didelių specialiųjų ugdymosi poreikių. ''')

    section_body(f"           7. NVŠ gavėjo mokamas Mokestis, pritaikius Sutarties 5 punkte nurodytą NVŠ krepšelio dydį pagal Sutarties 6 punkte nustatytas sąlygas, sudaro {user.price7} ({user.price7_in_words}) Eur.   ")
    small_brackets("(suma skaičiais ir žodžiais)")

    section_body('''         8.  NVŠ gavėjas moka visą Sutarties 4 punkte numatytą Mokestį nuo NVŠ gavėjo 
informavimo apie Sutarties 3.11 papunktyje nurodytas finansavimo sąlygas dienos. 
                 9. NVŠ gavėjas atsiskaito su NVŠ teikėju:
pirmą mėnesio savaitę ''')
    small_brackets("(mokėjimo terminai, būdas, kitos mokesčio už ugdymą pagal NVŠ programą mokėjimo sąlygos)")

    #IV invoice date changing reqs
    section_title("IV. Sutarties terminas, jos keitimo ir nutraukimo tvarka", 14)
    pdf.ln(5)

    section_body('''             10. Sutartis įsigalioja nuo jos pasirašymo dienos ir galioja iki NVŠ programos 
pabaigos, numatytos Sutarties 1 punkte, o sutartinių įsipareigojimų atžvilgiu – iki galutinio 
tarpusavio atsiskaitymo Sutarties III skyriuje nustatyta tvarka. 
                 11. Sutarties nutraukimo pagrindai: 
                 11.1. NVŠ gavėjas turi teisę vienašališkai nutraukti Sutartį, apie tai įspėjęs NVŠ teikėją 
jo nurodytu el. paštu prieš 30 darbo dienų ir visiškai atsiskaitęs su NVŠ teikėju; 
                 11.2.  NVŠ teikėjas turi teisę vienašališkai nutraukti Sutartį, jei NVŠ gavėjas nevykdo 
įsipareigojimų ir (arba) 1 (vieną) mėnesį nelanko NVŠ programos, apie tai įspėjęs NVŠ gavėją 
jo nurodytu el. paštu prieš 30 darbo dienų; 
                 11.3. abipusiu šalių sutarimu; 
                 11.4. kai šalys nevykdo savo įsipareigojimų. 
                 12. Sutartis gali būti keičiama arba sustabdoma abipusiu šalių susitarimu. Sutartis gali 
būti sustabdoma ne ilgiau nei 1 (vienam) mėnesiui. Visi Sutarties pakeitimai, pakeičiantys ir 
(ar) papildantys Sutarties sąlygas, šalių įsipareigojimus pagal Sutartį, įforminami pasirašant 
susitarimus dėl Sutarties pakeitimo ir yra neatsiejama šios Sutarties dalis.''')
    
    #V last section
    section_title("V. Baigiamosios nuostatos", 14)
    section_body('''             13. Pasikeitus adresams, telefonų ir faksų numeriams, elektroninio pašto adresams, 
banko rekvizitams, Sutarties šalys įsipareigoja apie tai nedelsdamos raštu informuoti viena kitą. 
                 14. Visi su šia Sutartimi susiję ginčai sprendžiami derybų būdu, o nesusitarus, ginčai 
sprendžiami Lietuvos Respublikos įstatymų nustatyta tvarka.  
                 15. Sutartis ir joje esantys asmens duomenys saugomi, vadovaujantis Lietuvos 
Respublikos  dokumentų ir archyvų įstatymu, Ikimokyklinio, priešmokyklinio, bendrojo 
ugdymo, kito vaikų neformaliojo ugdymo švietimo programas vykdančių švietimo įstaigų 
veiklos dokumentų saugojimo terminų rodykle, patvirtinta Lietuvos Respublikos švietimo, 
mokslo ir sporto ministro 2019 m. gruodžio 18 d. įsakymu Nr. V-1511 „Dėl Ikimokyklinio, 
priešmokyklinio, bendrojo ugdymo, kito vaikų neformaliojo ugdymo švietimo programas 
vykdančių švietimo įstaigų veiklos dokumentų saugojimo terminų rodyklės patvirtinimo“, ne 
ilgiau, nei to reikalauja duomenų tvarkymo tikslai ir nurodyta teisės aktuose, vėliau jie 
sunaikinami.  
                 16. Sutartyje vartojamos sąvokos atitinka Neformaliojo vaikų švietimo  programų 
finansavimo ir administravimo tvarkos apraše vartojamas sąvokas.  
                 17. Švietimo santykiai prasideda nuo Mokinio pirmos ugdymosi pagal NVŠ programą 
dienos. 
                 18. Sutartis turi būti sudaroma iki pirmos ugdymosi pagal NVŠ programą dienos.  
                 19. Sutarties nuostata, prieštaraujanti Švietimo įstatymui ir kitiems įstatymams, 
negalioja.  
                 20. Sutartis registruoja NVŠ teikėjas.  
                 21. Sutartyje neaptartos sąlygos sprendžiamos vadovaujantis Lietuvos Respublikos 
civilinio kodekso nuostatomis. 
                 22. Ši Sutartis sudaryta dviem vienodos teisinės galios egzemplioriais lietuvių kalba, 
po vieną kiekvienai šaliai.  
                 23. NVŠ gavėjo adresas ir kiti rekvizitai: ''')
    pdf.set_x(10)

    # Adding the table
    table_data_student = [
        ("", "NVŠ gavėjas / Mokinys"),
        ("Mokinio vardas, pavardė", ""),
        ("Mokinio atstovo vardas, pavardė (jeigu taikoma)", ""),
        ("Gyvenamosios vietos adresas ", ""),
        ("Pašto kodas ", ""),
        ("Telefonas ", ""),
        ("El. paštas ", ""),
    ]
    add_table(table_data_student)

    section_body("               24. NVŠ teikėjo adresas ir kiti rekvizitai: ")

    pdf.set_x(10)
    table_data_CBC = [
        ("", "NVŠ teikėjas / atstovas "),
        ("Juridinio asmens pavadinimas arba \nNVŠ teikėjo vardas, pavardė", "VŠĮ Capital Badminton Club "),
        ("Juridinio asmens kodas (jei taikoma) ", "301806862 "),
        ("Adresas ", "Kaštonų 5-12, Vilnius "),
        ("Pašto kodas", "LT-01107 "),
        ("Telefonas ", "869960684 "),
        ("El. paštas ", "Cbc.vilnius@gmail.com"),
        ("Banko rekvizitai ", ""),
        ("Atstovo vardas, pavardė (jeigu taikoma) ", ""),
    ]

    add_table(table_data_CBC)

# Adding signature section
    pdf.ln(10)

    # Left-aligned "NVŠ gavėjas" and right-aligned "NVŠ teikėjas"
    pdf.set_font("DejaVu", 'B', 11)
    pdf.cell(95, 5, "NVŠ gavėjas", 0, 0, 'L')  # Left-aligned
    pdf.cell(95, 5, "NVŠ teikėjas", 0, 1, 'R')  # Right-aligned
    pdf.set_font("DejaVu", '', 10)
    pdf.ln(5)
    pdf.cell(95, 5, "Mokinys arba mokinio atstovas", 0, 0, 'L')  # Left-aligned
    pdf.cell(95, 5, "NVŠ teikėjas arba jo atstovas", 0, 1, 'R')  # Right-aligned
    pdf.cell(95, 5, "__________________________________", 0, 0, 'L')  # Left-aligned
    pdf.cell(95, 5, "__________________________________", 0, 1, 'R')  # Right-aligned

    # Multi-cell text for both left and right alignment
    pdf.set_font("DejaVu", 'I', 8)
    y_position = pdf.get_y()
    pdf.set_x(10)  # Left-aligned text
    pdf.multi_cell(95, 5, "(vieno iš tėvų / globėjų vardas, pavardė, kai \nsutartį pasirašo tėvas / globėjas arba mokinio \nvardas, pavardė, kai sutartį pasirašo mokinys \nnuo 14 m. ) ", ln=0, align='L')
    pdf.set_y(y_position)
    pdf.set_x(105)  # Right-aligned text (starting from X = 105, adjust as needed)
    pdf.multi_cell(95, 5, "(NVŠ teikėjo pavadinimas, atstovo pareigos, \nvardas, pavardė) ", ln=1, align='R')
    pdf.ln(10)
    # Reset font for normal text and signature area
    pdf.set_font("DejaVu", '', 10)

    pdf.ln(5)
    pdf.cell(95, 5, "__________________________________", 0, 0, 'L')  # Left-aligned
    pdf.image("Res\Pics\parasas auros.png", x=105)
    #pdf.cell(95, 5, "__________________________________", 0, 1, 'R')  # Right-aligned
    pdf.set_font("DejaVu", 'I', 8)
    pdf.cell(95, 5, "(parašas)", ln=0, align='L')  # Left-aligned
    pdf.cell(95, 5, "(parašas)", ln=1, align='R')  # Right-aligned
    
    pdf.set_font("DejaVu", '', 10)
    pdf.ln(10)
    section_body("Jeigu sutartį pasirašė mokinys nuo 14 iki 18 metų")
    pdf.ln(5)
    pdf.multi_cell(0, 5, "Sutinku, kad mano sūnus / dukra / globotinis (-ė) dalyvautų NVŠ teikėjo vykdomoje NVŠ programoje ir pasirašytų Sutartį.")
    pdf.ln(5)
    pdf.cell(70, 5, "_________________________", align='L')  # Left-aligned
    pdf.set_font("DejaVu", 'I', 8)
    pdf.ln(5)
    pdf.cell(70, 5, "(vieno iš tėvų / globėjų vardas, pavardė)", align='L')  # Left-aligned

    pdf.ln(10)
    pdf.cell(70, 5, "(parašas)", align='L')  # Left-aligned



    # Save the PDF
    pdf.output(pdf_file_path)