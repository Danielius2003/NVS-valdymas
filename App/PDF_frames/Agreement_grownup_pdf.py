import os
from fpdf import FPDF
from datetime import datetime

this_year = datetime.now().year
def create_agreement_pdf_grownup(pdf_file_path, user):
    # test_pdf_agreement_grownup_split_points.py


# --------- CONFIG ----------
    FONT_DIR = r"Res\Fonts"   # adjust if needed
    OUT_PDF = "sutartis_megejams_2025_2026_split.pdf"

    F1 = os.path.join(FONT_DIR, "DejaVuSans.ttf")
    F2 = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
    F3 = os.path.join(FONT_DIR, "DejaVuSans-Oblique.ttf")

    for p in (F1, F2, F3):
        if not os.path.exists(p):
            raise FileNotFoundError(f"Font not found: {p}\nPlease set FONT_DIR correctly.")

    def insert_soft_breaks(text, max_len=40):
        """
        Insert zero-width space into tokens longer than max_len to allow breaking.
        """
        zw = "\u200B"
        parts = []
        for token in text.split(" "):
            if len(token) > max_len:
                chunks = [token[i:i+max_len] for i in range(0, len(token), max_len)]
                parts.append(zw.join(chunks))
            else:
                parts.append(token)
        return " ".join(parts)

    class PDF(FPDF):
        def header(self): pass
        def footer(self): pass

    pdf = PDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.add_font("DejaVu", "", F1, uni=True)
    pdf.add_font("DejaVu", "B", F2, uni=True)
    pdf.add_font("DejaVu", "I", F3, uni=True)
    pdf.set_left_margin(15)
    pdf.set_right_margin(15)
    pdf.set_font("DejaVu", "", 11)
    lh = 6  # line height

    # --------- Editable sections dictionary ----------
    # Each key is a label you can edit individually.
    sections = {
        "header_line": "VIEŠOJI ĮSTAIGA CAPITAL BADMINTON CLUB Tel.:8 699 60684; El. p. cbc.vilnius@gmail.com; Svetainė: www.cbc.lt",
        "title": "SPORTO MOKYMO SUTARTIS",
        "date_nr": f"{this_year} m. rugsėjo mėn 01 d. Nr.{user.agreement_nr}",
        "intro_1": "Viešoji įstaiga „Capital Badminton Club “, įmonės kodas 301806862, (toliau – CBC), atstovaujama prezidentės Aurelijos Pakšytės, veikiančio pagal Viešosios įstaigos „Capital Badminton Club“ įstatus, ir",
        "intro_2": f"Mėgėjo vardas, pavardė (toliau – Mėgėjas): {user.name}",
        "intro_3": "toliau abu kartu vadinami „Šalimis“, o kiekvienas atskirai „Šalimi“, sudarėme šią Sporto mokymo sutartį, (toliau – Sutartis):",

        # Section 1
        "1.": "1. SUTARTIES DALYKAS IR OBJEKTAS",
        "1.1": f"1.1 Šia Sutartimi CBC įsipareigoja teikti Mėgėjui metodines ir praktines badmintono mokymo paslaugas grupinių badmintono treniruočių metu {user.point1_1}. Mėgėjas įsipareigoja dalyvauti CBC grupinėse badmintono treniruotėse skiriant jiems maksimalų dėmesį, energiją ir gebėjimus, siektų sportinių rezultatų, laikytis badmintono treniruočių programos, CBC nustatytų taisyklių ir tvarkos, būti draugišku ir disciplinuotu trenerių ir kitų Mėgėjų atžvilgiu, bei įsipareigoja mokėti šioje Sutartyje nustatytus mokėjimus.",
        "1.2": f"1.2. CBC {this_year}/{this_year+1} sezonas tęsiasi nuo {this_year} m. rugpjūčio 15 d. iki {this_year+1} m. birželio 25 d. kaip pagrindiniai sezono mėnesiai (liepos bei rugpjūčio mėn. treniruotės vyksta pagal atskirą Šalių susitarimą).",

        # Section 2
        "2.": "2. ŠALIŲ TEISĖS IR PAREIGOS",
        "2.1": "2.1. Šalys patvirtina, kad vykdydamos šią sutartį laikysis esminių sportinės veiklos principų (lygiateisiškumo, žiūrovų ir sporto renginių dalyvių saugumo, dopingo nevartojimo, kilnaus elgesio, nešališkumo).",
        "2.2": "2.2. CBC įsipareigoja:",
        "2.2.1": "2.2.1. Treniruoti Mėgėjus badmintono varžyboms ir kitiems renginiams;",
        "2.2.2": "2.2.2. Treniruotės metu laikytis visų darbo saugos, priešgaisrinių, sanitarinių taisyklių reikalavimų;",
        "2.2.3": "2.2.3. Aprūpinti Mėgėjus pagrindiniu treniruočių ar varžybų inventoriumi: sporto sale, plastikiniais badmintono kamuoliais, tinklais, stovais ir pan.",
        "2.3": "2.3. Šalių sutarimu, bendro pobūdžio varžybų ar treniruočių vaizdai nėra laikomi privačiu Mėgėjo atvaizdu ir CBC turi teisę tokio tipo vaizdus naudoti neatlygintinai be Mėgėjo sutikimo ar kitų apribojimų CBC veiklos rinkodarai bei informacijos pateikimui apie CBC veiklą bet kokiame formate, priemonėje, bet kokia apimtimi. Individualus atvaizdas gali būti naudojamas tik gavus išankstinį Mėgėjo sutikimą. VŠĮ Capital Badminton Club PRIVATUMO POLITIKA Galioja nuo 2018 m. gegužės 25 d.",
        "2.4": "2.4. Mėgėjas įsipareigoja:",
        "2.4.1": "2.4.1. Nuo Sutarties sudarymo dienos dalyvauti CBC organizuojamose grupinėse badmintono treniruotėse, varžybose (pagal galimybes) ir kituose renginiuose pagal nustatytą grafiką ir laiką, skiriant jiems maksimalų dėmesį, energiją ir gebėjimus, taip pat susilaikyti nuo neprotingos fizinės rizikos ar veiklos, kuri gali lemti susirgimą, susižalojimą, negalią ar mirtį ir laikytis su šios Sutarties vykdymu susijusių CBC administracijos, trenerio nurodymų, gydytojų rekomendacijų, visuotinai priimtinų elgesio normų, badmintono žaidimo taisyklių ir varžybų nuostatų;",
        "2.4.2": "2.4.2. Nepasibaigus šiai Sutarčiai, nedalyvauti kitų badmintono mokyklų, klubų ar komandų veikloje be raštiško arba žodinio CBC administracijos ar trenerio sutikimo;",
        "2.4.3": "2.4.3. Vieną kartą per metus savo lėšomis tikrinti sveikatą;",
        "2.4.4": "2.4.4. Nedelsiant raštu ar žodžiu informuoti CBC administracija arba trenerį apie bet kokius neįprastus, sportinėms traumoms būdingus sveikatos sutrikimus, pastebėtas alergines reakcijas ar bet kokio pobūdžio kitokius fizinius sutrikimus, kurie gali turėti įtakos parenkant Mėgėjui tinkamą fizinį krūvį ar jo vykdymo priemones;",
        "2.4.5": "2.4.5. Atlyginti visą žalą tuo atveju, jei pažeidžia šią Sutartį, nesilaiko pareigos elgtis pagarbiai su treneriais ar kitais mėgėjais, gadina CBC inventorių ar kitais būdais pažeidžia saugaus elgesio ir darbo taisykles;",
        "2.4.6": "2.4.6. Pasibaigus Sutarties galiojimui arba nutraukus Sutartį prieš terminą, ne vėliau kaip paskutinę Sutarties galiojimo dieną grąžinti CBC Mėgėjui perduotą aprangą, kitą inventorių, išskyrus atvejus, kai aprangą ar kitą inventorių Mėgėjas įsigijo savo lėšomis. Grąžinamas turtas turi būti ne blogesnės būklės nei buvo jį išduodant atsižvelgiant į natūralų nusidėvėjimą;",
        "2.4.7": "2.4.7. Susilaikyti ir užtikrinti, nuo bet kokių veiksmų, įskaitant (bet neapsiribojant) pasisakymus, komentarus trečioms šalims, kurie galėtų diskredituoti CBC, jos narius, varžybų dalyvius. Viešoje erdvėje (interneto svetainėse, forumuose, socialiniuose tinkluose, tinklaraščiuose ir kt.) savo nuotraukomis, komentarais, posakiais nediskriminuoti CBC, trenerių ar Mėgėjų vardo, taip pat nesiimti jokių veiksmų, kurie galėtų pakenkti CBC, nacionalinių ir tarptautinių badmintono organizacijų interesams.",
        "2.4.8": "2.4.8. Mėgėjui pažeidus 2.4.1. bei 2.4.7. punktų nuostatas ir nepaklūstant trenerio įspėjimams, treneris, pasitaręs su CBC administracija, turi teisę imtis korekcinių veiksmų, o kraštutiniu atveju – pašalinti Mėgėją iš treniruočių proceso.",

        # Section 3
        "3.": "3. MOKĖJIMAI IR MOKĖJIMO TVARKA",
        "3.1": f"3.1. {user.point3_1} pagal 2017-09-01 nuomos sutartį su UAB „Vandens parku“ į VŠĮ Capital Badminton Club surenkamas įmokas už paslaugas. Visos kainos yra skelbiamos www.cbc.lt.",
        "3.2": "3.2. Mėgėjui laiku nesumokėjus už paslaugas, CBC turi teisę pareikalauti mokėti 0,02% dydžio delspinigius nuo nesumokėtos sumos už kiekvieną praleistą kalendorinę dieną. Mėgėjui vėluojant atsiskaityti už suteiktas paslaugas ilgiau nei 30 kalendorinių dienų, skolos išieškojimas perduodamas trečiajai šaliai – įsiskolinimų valdymo bendrovei. Skolos išieškojimo kaštus apmoka Mėgėjas.",
        "3.3": "3.3. Į šios Sutarties 3.1. p. nurodytą mokestį nėra įskaičiuotos išlaidos už dalyvavimą CBC organizuojamose stovyklose ir kituose komerciniuose renginiuose, aprūpinimą vardine varžybų apranga ar kitomis Mėgėjo motyvacijos bei užimtumo priemonėmis. CBC turi teisę paprašyti papildomų mokėjimų už atitinkamas priemones ar dalyvavimą atitinkamuose renginiuose (stovyklose, varžybose).",
        "3.4": "3.4. CBC turi teisę keisti abonementinį mokestį: prieš 30 d. Informuojant apie tai kita šalį.",

        # Section 4
        "4.": "4. SUTARTIES GALIOJIMAS IR PASIBAIGIMAS",
        "4.1": f"4.1 CBC {this_year}/{this_year+1} sezonas tęsiasi nuo {this_year} m. rugpjūčio 15 d. iki {this_year+1} m. birželio 24d",
        "4.2": "4.2. Norėdamas nutraukti (sustabdyti) Sutartį, Mėgėjas privalo ne mažiau nei prieš 30 d. kreiptis į CBC administraciją el.p. cbc.vilnius@gmail.com su prašymu dėl Sutarties nutraukimo (sustabdymo). Sutartis bus nutraukta (sustabdyta) tik visiškai atsiskaičius su CBC už suteiktas paslaugas.",
        "4.3": "4.3. CBC turi teisę vienašališkai nutraukti Sutartį arba ją pakeisti, įspėjus Mėgėją ne mažiau kaip prieš 30 d.",

        # Section 5
        "5.": "5. ŠALIŲ ATSAKOMYBĖ",
        "5.1": "5.1. Jei CBC ar Mėgėjas pažeidžia Sutartį, kita Šalis turi teisę reikalauti atlyginti su pažeidimu susijusius nuostolius. Mėgėjas, suprasdamas, kad badmintonas yra tokia sporto šaka kurioje žaidžiant vienoje aikštelėje galimas žaidėju susistumimas ir susitrankimas raketėmis, ateidamas į treniruotes prisiima riziką dėl visų sportinių sužeidimų ir traumų, įvykusių treniruočių ir/ ar rungtynių metu.",

        # Section 6
        "6.": "6. BAIGIAMOSIOS NUOSTATOS",
        "6.1": "6.1. Esant bet kokiems prieštaravimams ar kitokiems neatitikimams tarp šios ir kitų, jau sudarytų ar ateityje sudaromų sutarčių ar susitarimų, nustatančių Šalių tarpusavio pareigas, turi būti vadovaujamasi šios Sutarties nuostatomis, išskyrus tuos atvejus, kai Šalys aiškiai raštu nurodo, jog šios Sutarties nuostatos netaikomos arba neturi pirmenybės.",
        "6.2": "6.2. Šalys, pasirašydamos šią Sutartį, patvirtina, kad šios Sutarties sąlygų turinys Šalims yra suprantamas, aiškus ir atitinka Šalių išreikštą valią.",
        "6.3": "6.3. Ginčai tarp Šalių sprendžiami derybų būdu. Nepavykus ginčų išspręsti derybų būdu, ginčai sprendžiami Lietuvos Respublikos teisės aktų nustatyta tvarka.",
        "6.4": "6.4. Ši Sutartis sudaryta lietuvių kalba, dviem egzemplioriais, turinčiais vienodą juridinę galią, – po vieną kiekvienai Šaliai.",

        # Section 7 will be special (two columns), but we keep the content editable
        "7.": "7. ŠALIŲ REKVIZITAI IR PARAŠAI",
        "7.cbc_title": "Capital Badminton Club:",
        "7.cbc_org": "Viešoji įstaiga „Capital Badminton Club “",
        "7.cbc_address": "Kaštonų g.5 – 12, Vilnius, į/k. 301806862, tel. 8 699 60684, el. paštas: cbc.vilnius@gmail.com",
        "7.cbc_pres": "Klubo prezidentė\nAurelija Pakšytė",
        "7.cbc_sig": "Parašas:",

        "7.megejas_title": "MEGĖJAS:",
        "7.megejas_fields": f"Vardas, pavardė: {user.name}\nTelefonas: {user.phone}\nEl. paštas: {user.email}\n\nGRUPĖ: {user.group}\n\nParašas:",
    }

    # --------- Rendering logic ----------
    # Helper to draw a section key in bold + content separately
    def draw_section_title(key_label):
        pdf.set_font("DejaVu", "B", 11)
        pdf.multi_cell(0, lh, sections[key_label])
        pdf.ln(2)
        pdf.set_font("DejaVu", "", 11)

    # Header / title / intro
    pdf.set_font("DejaVu", "B", 12)
    pdf.multi_cell(0, lh, sections["header_line"])
    pdf.ln(4)

    pdf.set_font("DejaVu", "B", 14)
    pdf.cell(0, lh+2, sections["title"], ln=True, align="C")
    pdf.ln(4)

    pdf.set_font("DejaVu", "", 11)
    pdf.multi_cell(0, lh, sections["date_nr"])
    pdf.ln(2)

    for k in ("intro_1", "intro_2", "intro_3"):
        text = insert_soft_breaks(sections[k])
        pdf.multi_cell(0, lh, text)
        pdf.ln(2)

    # Now draw each numbered section and its subpoints in order.
    order = [
        "1.", "1.1", "1.2",
        "2.", "2.1", "2.2", "2.2.1", "2.2.2", "2.2.3", "2.3",
        "2.4", "2.4.1", "2.4.2", "2.4.3", "2.4.4", "2.4.5", "2.4.6", "2.4.7", "2.4.8",
        "3.", "3.1", "3.2", "3.3", "3.4",
        "4.", "4.1", "4.2", "4.3",
        "5.", "5.1",
        "6.", "6.1", "6.2", "6.3", "6.4",
    ]

    for key in order:
        if key in sections:
            # treat headings (single-number keys like "1.") as bold titles
            if key.endswith(".") and len(key) <= 2:
                draw_section_title(key)
            else:
                pdf.set_font("DejaVu", "", 11)
                text = insert_soft_breaks(sections[key])
                pdf.multi_cell(0, lh, text)
                pdf.ln(1)

    # --------- Section 7: two-column editable ----------
    pdf.ln(4)
    draw_section_title("7.")

    # compute column widths
    page_w = pdf.w - pdf.l_margin - pdf.r_margin
    gap = 10
    col_w = (page_w - gap) / 2

    y0 = pdf.get_y()

    # Left column - CBC
    left_block = "\n".join([
        sections["7.cbc_title"],
        sections["7.cbc_org"],
        sections["7.cbc_address"],
        "",
        sections["7.cbc_pres"],
        "",
        sections["7.cbc_sig"],
    ])
    left_block = insert_soft_breaks(left_block)

    pdf.set_xy(pdf.l_margin, y0)
    pdf.set_font("DejaVu", "", 11)
    pdf.multi_cell(col_w, lh, left_block, align="L")

    # Right column - Megejas
    right_block = "\n".join([
        sections["7.megejas_title"],
        sections["7.megejas_fields"],
    ])
    right_block = insert_soft_breaks(right_block)

    x_right = pdf.l_margin + col_w + gap
    pdf.set_xy(x_right, y0)
    pdf.multi_cell(col_w, lh, right_block, align="L")

    pdf.image("Res\Pics\parasas auros.png", x=30, w=30, h=20)

    # If you want signature lines further down, add vertical space or new page
    pdf.ln(10)

    pdf.output(pdf_file_path)
    print(f"PDF generated: {pdf_file_path}")
