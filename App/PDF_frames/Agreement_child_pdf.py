# create_contract_compact_full.py
import os
from fpdf import FPDF
from datetime import datetime

this_year = datetime.now().year

FONT_DIR = r"Res\Fonts"

F1 = os.path.join(FONT_DIR, "DejaVuSans.ttf")
F2 = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
F3 = os.path.join(FONT_DIR, "DejaVuSans-Oblique.ttf")

# ---------- small util ----------
def wrap_text_to_lines(pdf_obj, text, max_width):
    """Wrap `text` to visual lines that fit `max_width`. Returns list of lines.
       (This is only to compute strings; printing uses pdf.cell for each line.)"""
    if text is None:
        return []
    lines = []
    for para in str(text).split("\n"):
        para = para.rstrip()
        if para == "":
            lines.append("")
            continue
        words = para.split(" ")
        cur = words[0]
        for w in words[1:]:
            if pdf_obj.get_string_width(cur + " " + w) <= max_width:
                cur = cur + " " + w
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines

# ---------- main ----------
def create_agreement_pdf_child(pdf_file_path, user):
    # fonts
    for p in (F1, F2, F3):
        if not os.path.exists(p):
            raise FileNotFoundError(f"Font not found: {p}\nPlease set FONT_DIR correctly.")

    pdf = FPDF(unit="mm", format="A4")
    pdf.set_auto_page_break(True, margin=15)
    pdf.add_page()
    pdf.add_font("DejaVu", "", F1, uni=True)
    pdf.add_font("DejaVu", "B", F2, uni=True)
    pdf.add_font("DejaVu", "I", F3, uni=True)
    pdf.set_left_margin(15)
    pdf.set_right_margin(15)

    lh = 6
    page_w = pdf.w - pdf.l_margin - pdf.r_margin

    # ---------- full contract text (literal content) ----------
    header = "VIEŠOJI ĮSTAIGA CAPITAL BADMINTON CLUB  Tel.:8 699 60684;\n El. p. cbc.vilnius@gmail.com; www.cbc.lt"
    title = "SPORTO MOKYMO SUTARTIS"
    date_nr = f"{this_year} m. rugsėjo mėn. 01 d. Nr.{user.agreement_nr}"

    intro_1 = ("Viešoji įstaiga „Capital Badminton Club “, įmonės kodas 301806862, (toliau – CBC), atstovaujama prezidentės Aurelijos Pakšytės, "
               "veikiančios pagal Viešosios įstaigos „Capital Badminton Club“ įstatus (toliau vadinama „Paslaugų teikėjas“) ir")
    intro_2 = f"Mokinio atstovo vardas, pavardė (toliau – Atstovas): {user.parents_name}"
    intro_3 = f"Atstovaujamo vaiko vardas ir pavardė (toliau – Mokinys): {user.name}"
    intro_4 = ("toliau abu kartu vadinami „Šalimis“, o kiekvienas atskirai „Šalimi“, sudarėme šią sutartį dėl badmintono pamokų "
               "paslaugų teikimo, (toliau – Sutartis):")

    # full numbered clauses exactly as you supplied
    p1 = "1. SUTARTIES DALYKAS IR OBJEKTAS"
    p1_1 = ("1.1 Šia Sutartimi CBC įsipareigoja Mokiniui teikti Mokiniui metodines ir praktines badmintono mokymo paslaugas "
            f"grupinių badmintono treniruočių metu, kurios vyksta {user.point1_1}. (toliau vadinama “paslaugos” arba “badmintono treniruotės”) "
            "Mokinys ir Mokinio Atstovas įsipareigoja už paslaugas sumokėti Paslaugų teikėjui atlyginimą šioje Sutartyje numatyta tvarka ir terminais, laikytis Badmintono treniruočių ir stovyklos programos, būti draugišku, palaikančiu ir disciplinuotu trenerių ir kitų Mokinių atžvilgiu.")
    p1_2 = f"1.2. CBC {this_year}/{this_year+1} sezonas tęsiasi nuo {this_year} m. rugsėjo 1 d. iki {this_year+1} m. birželio 25 d."

    p2 = "2. ŠALIŲ TEISĖS IR PAREIGOS"
    p2_1 = ("2.1. Šalys patvirtina, kad vykdydamos šią sutartį laikysis esminių sportinės veiklos principų (lygiateisiškumo, žiūrovų ir sporto renginių dalyvių saugumo, dopingo nevartojimo, kilnaus elgesio, nešališkumo).")
    p2_2 = "2.2. CBC įsipareigoja:"
    p2_2_1 = "2.2.1. Treniruoti Mokinį;"
    p2_2_2 = "2.2.2. Treniruotės metu laikytis visų darbo saugos, priešgaisrinių, sanitarinių taisyklių reikalavimų;"
    p2_2_3 = "2.2.3. Aprūpinti Mokinį pagrindiniu treniruočių inventoriumi."
    p2_3 = ("2.3. Šalių sutarimu, bendro pobūdžio treniruočių vaizdai nėra laikomi privačiu Mokinio atvaizdu ir CBC turi teisę tokio tipo vaizdus naudoti neatlygintinai be Mokinio ar jo Atstovo sutikimo ar kitų apribojimų CBC veiklos rinkodarai bei informacijos pateikimui apie CBC veiklą bet kokiame formate, priemonėje, bet kokia apimtimi. Individualus Mokinio atvaizdas gali būti naudojamas tik gavus išankstinį Atstovo sutikimą.")
    p2_3_1 = "2.3.1. Visi duomenys tvarkomi, saugomi ir apdorojami pagal CBC privatumo politiką VŠĮ Capital Badminton Club PRIVATUMO POLITIKA Galioja nuo 2018 m. gegužės 25 d."
    p2_4 = "2.4. Atstovas įsipareigoja užtikrinti, kad:"
    p2_4_1 = ("2.4.1. Mokinys nuo Sutarties sudarymo dienos treniruotėse, pagal nustatytą grafiką ir laiką, skiriant jiems maksimalų dėmesį, energiją ir gebėjimus, taip pat susilaikys nuo neprotingos fizinės rizikos ar veiklos, "
              "kuri gali lemti susirgimą, susižalojimą, negalią ar mirtį ir laikysis su šios Sutarties vykdymu susijusių CBC administracijos, trenerio nurodymų, gydytojų rekomendacijų, visuotinai priimtinų elgesio normų;")
    p2_4_3 = ("2.4.3. Ne rečiau kaip vieną kartą per metus Mokinio lėšomis būtų tikrinama Mokinio sveikata, o šio patikrinimo duomenys, nustatytos medicininės pažymos forma, būtų pateikta CBC. Jeigu pažyma nepateikiama, CBC turi teisę neleisti Mokiniui mokytis. Šiuo atveju laikoma, kad Mokinys nesimoko dėl savo kaltės.")
    p2_4_4 = ("2.4.4. Atstovas privalo nedelsiant raštu informuoti CBC apie bet kokius neįprastus, sportinėms traumoms būdingus sveikatos sutrikimus, pastebėtas alergines reakcijas ar bet kokio pobūdžio kitokius fizinius ar elgesio sutrikimus, kurie gali turėti įtakos parenkant Mokinio būklei tinkamą fizinį krūvį ar jo vykdymo priemones;")
    p2_4_5 = ("2.4.5. Atstovas privalo nedelsiant imtis disciplinos priemonių ir atlyginti visą žalą tuo atveju, jei Mokinys pažeidžia šią Sutartį, nesilaiko pareigos elgtis pagarbiai su treneriais ar kitais mokiniais, gadina CBC inventorių ar kitais būdais pažeidžia saugaus elgesio ir darbo taisykles;")
    p2_4_6 = ("2.4.6. Mokinys privalo laikytis Paslaugų teikėjo patvirtintų CBC vidaus tvarkos taisyklių, taip pat trenerio nurodymų, viešosios tvarkos taisyklių, drausmės. Šalys susitaria, kad šiame punkte įvardintų taisyklių/ instrukcijų bei sąlygų pažeidimas (nesilaikymas arba netinkamas laikymasis) bus laikomas esminiu Sutarties pažeidimu.")
    p2_4_7 = ("2.4.7. Pasibaigus Sutarties galiojimui arba nutraukus Sutartį prieš terminą, ne vėliau kaip paskutinę Sutarties galiojimo dieną grąžinti CBC Mokiniui perduotą aprangą, kitą inventorių, išskyrus atvejus, kai aprangą ar kitą inventorių Mokinys ar jo Atstovas įsigijo savo lėšomis. Grąžinamas turtas turi būti ne blogesnės būklės nei buvo jį išduodant atsižvelgiant į natūralų nusidėvėjimą;")
    p2_4_8 = ("2.4.8. Susilaikyti ir užtikrinti, kad Mokinys susilaikytų nuo bet kokių veiksmų, įskaitant (bet neapsiribojant) pasisakymus, komentarus trečioms šalims, kurie galėtų diskredituoti CBC, jos narius, treniruočių dalyvius. Viešoje erdvėje (interneto svetainėse, forumuose, socialiniuose tinkluose, tinklaraščiuose ir kt.) savo nuotraukomis, komentarais, posakiais  nediskriminuoti CBC, trenerių ar mokinių vardo, taip pat nesiimti jokių veiksmų, kurie galėtų pakenkti CBC interesams.")
    p2_4_9 = ("2.4.9. Mokiniui pažeidus 2.4.1., 2.4.6. ir 2.4.7. punktų nuostatas ir nepaklūstant trenerio įspėjimams, treneris, pasitaręs su CBC administracija, turi teisę imtis žalingo Mokinio elgesio korekcinių veiksmų, o kraštutiniu atveju – pašalinti Mokinį iš treniruočių proceso, stabdyti arba nutraukti Sutartį apie tai informavęs mokinio Atstovą.")

    p3 = "3. MOKĖJIMAI IR MOKĖJIMO TVARKA"
    p3_1 = (f"3.1. {user.point3_1}, pagal 2017-09-01 nuomos sutartį su UAB „Vandens parku“ į VŠĮ Capital Badminton Club surenkamas įmokas  už paslaugas.")
    p3_2 = "3.2. Sporto stovyklos, ir kiti renginiai organizuojami už papildomą mokestį."
    p3_3 = ("3.3. Mokinio atstovui laiku nesumokėjus už paslaugas, CBC turi teisę pareikalauti mokėti 0,02% dydžio delspinigius nuo nesumokėtos sumos už kiekvieną praleistą kalendorinę dieną. Mokinio atstovui vėluojant atsiskaityti už suteiktas paslaugas ilgiau nei 30 kalendorinių dienų, skolos išieškojimas perduodamas trečiajai šaliai – įsiskolinimų valdymo bendrovei. Skolos išieškojimo kaštus apmoka Mėgėjas.")
    p3_6 = ("3.6. Į šios Sutarties 3.1. p. nurodytą mokestį nėra įskaičiuotos išlaidos už dalyvavimą CBC organizuojamose stovyklose ir kituose komerciniuose renginiuose, aprūpinimą vardine varžybų apranga ar kitomis Mokinio motyvacijos bei užimtumo priemonėmis. CBC turi teisę paprašyti papildomų mokėjimų už atitinkamas priemones ar dalyvavimą atitinkamuose renginiuose (stovyklose, varžybose).")
    p3_7 = "3.7. CBC turi teisę keisti abonementinį mokestį: prieš 30 d.d. Informuojant apie tai kita šalį."

    p4 = "4. SUTARTIES GALIOJIMAS IR PASIBAIGIMAS"
    p4_1 = "4.1. Sutartis įsigalioja nuo tos dienos, kai Mokinys atvyksta į pirmą treniruotę."
    p4_2 = ("4.2. Norėdamas nutraukti (sustabdyti) Sutartį, Atstovas privalo ne mažiau nei prieš 30 d.d. kreiptis į CBC administraciją el.p. info@cbc.lt su prašymu dėl Sutarties nutraukimo (sustabdymo). Sutartis bus nutraukta (sustabdyta) tik visiškai atsiskaičius su CBC už suteiktas paslaugas.")
    p4_3 = "4.3. CBC turi teisę vienašališkai nutraukti Sutartį arba ją pakeisti, įspėjus Atstovą ne mažiau kaip prieš 30 d.d."

    p5 = "5. ŠALIŲ ATSAKOMYBĖ"
    p5_1 = ("5.1. Jei CBC ar Mokinys pažeidžia Sutartį, kita Šalis turi teisę reikalauti atlyginti su pažeidimu susijusius nuostolius. Atstovas, suprasdamas, kad leisdamas Mokinį į treniruotes prisiima riziką dėl visų sportinių sužeidimų ir traumų, įvykusių treniruotėse.")

    p6 = "6. BAIGIAMOSIOS NUOSTATOS"
    p6_1 = ("6.1. Esant bet kokiems prieštaravimams ar kitokiems neatitikimams tarp šios ir kitų, jau sudarytų ar ateityje sudaromų sutarčių ar susitarimų, nustatančių Šalių tarpusavio pareigas, turi būti vadovaujamasi šios Sutarties nuostatomis, išskyrus tuos atvejus, kai Šalys aiškiai raštu nurodo, jog šios Sutarties nuostatos netaikomos arba neturi pirmenybės.")
    p6_2 = "6.2. Šalys, pasirašydamos šią Sutartį, patvirtina, kad šios Sutarties sąlygų turinys Šalims yra suprantamas, aiškus ir atitinka Šalių išreikštą valią."
    p6_3 = "6.3. Ginčai tarp Šalių sprendžiami derybų būdu. Nepavykus ginčų išspręsti derybų būdu, ginčai sprendžiami Lietuvos Respublikos teisės aktų nustatyta tvarka."
    p6_4 = "6.4. Ši Sutartis sudaryta lietuvių kalba, dviem egzemplioriais, turinčiais vienodą juridinę galią, – po vieną kiekvienai Šaliai."

    left_7 = [
        "Capital Badminton Club:",
        "Viešoji įstaiga „Capital Badminton Club “",
        "Kaštonų g.5 – 12, Vilnius,",
        "į/k. 301806862,",
        "tel. 8 699 60684",
        "el. paštas: cbc.vilnius@gmail.com",
        "",
        "Klubo prezidentė",
        "Aurelija Pakšytė",
        "",
        "Parašas:"
    ]
    right_7 = [
        "ATSTOVAS:",
        f"Vardas, pavardė: {user.parents_name}",
        f"El.paštas:{user.email}",
        "Parašas: ______________________________",
        "",
        "MOKINIO LANKOMA GRUPĖ:",
        f"{user.group}"
    ]

    # ---------- compact renderer (all printing uses pdf.cell) ----------
    def render_lines(lines):
        """lines: list of tuples (text, style, indent)
           style: '', 'B' or 'I' ; indent: mm"""
        for text, style, indent in lines:
            if text is None:
                continue
            pdf.set_font("DejaVu", style or "", 11)
            max_w = page_w - indent
            wrapped = wrap_text_to_lines(pdf, text, max_w)
            for ln in wrapped:
                pdf.set_x(pdf.l_margin + indent)
                pdf.cell(0, lh, ln, 0, 1)
            # small extra spacing after bold headings
            if style == "B":
                pdf.ln(1)

    def hr():
        x1 = pdf.l_margin
        x2 = pdf.w - pdf.r_margin
        y = pdf.get_y() + 2
        pdf.line(x1, y, x2, y)
        pdf.ln(6)

    def render_columns(left_list, right_list, gap=10):
        col_w = (page_w - gap) / 2
        max_lines = max(len(left_list), len(right_list))
        needed_h = max_lines * lh
        if pdf.get_y() + needed_h > pdf.h - pdf.b_margin:
            pdf.add_page()
        y0 = pdf.get_y()
        x_left = pdf.l_margin
        x_right = pdf.l_margin + col_w + gap
        pdf.set_font("DejaVu", "", 11)
        for i in range(max_lines):
            l = left_list[i] if i < len(left_list) else ""
            r = right_list[i] if i < len(right_list) else ""
            pdf.set_xy(x_left, y0 + i*lh)
            pdf.cell(col_w, lh, l, 0, 0)
            pdf.set_xy(x_right, y0 + i*lh)
            pdf.cell(col_w, lh, r, 0, 0)
        pdf.set_xy(pdf.l_margin, y0 + needed_h)
        pdf.ln(4)

    # ---------- produce PDF ----------
    # header
    pdf.set_font("DejaVu", "B", 10)
    pdf.cell(0, 10, header, 0, 1, 'C')
    pdf.ln(4)
    pdf.set_font("DejaVu", "B", 14)
    pdf.cell(0, 10, title, 0, 1, 'C')
    pdf.ln(4)
    pdf.set_font("DejaVu", "", 11)
    pdf.cell(0, lh, date_nr, 0, 1)
    pdf.ln(2)

    # intro
    render_lines([
        (intro_1, "", 0),
        (intro_2, "", 0),
        (intro_3, "", 0),
        (intro_4, "", 0),
    ])
    pdf.ln(2)
    hr()

    # clauses grouped as blocks for compactness
    blocks = [
        [(p1, "B", 0), (p1_1, "", 6), (p1_2, "", 6)],
        [(p2, "B", 0), (p2_1, "", 6), (p2_2, "B", 6), (p2_2_1, "", 12), (p2_2_2, "", 12), (p2_2_3, "", 12),
         (p2_3, "", 6), (p2_3_1, "", 6), (p2_4, "B", 6), (p2_4_1, "", 12), (p2_4_3, "", 12), (p2_4_4, "", 12),
         (p2_4_5, "", 12), (p2_4_6, "", 12), (p2_4_7, "", 12), (p2_4_8, "", 12), (p2_4_9, "", 12)],
        [(p3, "B", 0), (p3_1, "", 6), (p3_2, "", 6), (p3_3, "", 6), (p3_6, "", 6), (p3_7, "", 6)],
        [(p4, "B", 0), (p4_1, "", 6), (p4_2, "", 6), (p4_3, "", 6)],
        [(p5, "B", 0), (p5_1, "", 6)],
        [(p6, "B", 0), (p6_1, "", 6), (p6_2, "", 6), (p6_3, "", 6), (p6_4, "", 6)],
    ]

    for blk in blocks:
        render_lines(blk)
        hr()

    # section 7 columns
    render_lines([("7. ŠALIŲ REKVIZITAI IR PARAŠAI", "B", 0)])
    render_columns(left_7, right_7)

    # signature lines under the two columns
    sig_y = pdf.get_y() + 6
    col_w = (page_w - 10) / 2
    left_sig_x = pdf.l_margin + 10
    right_sig_x = pdf.l_margin + col_w + 10 + 10
    line_w = col_w - 20
    pdf.line(left_sig_x, sig_y, left_sig_x + line_w, sig_y)
    pdf.line(right_sig_x, sig_y, right_sig_x + line_w, sig_y)

    pdf.image("Res\Pics\parasas auros.png", x=30, w=30, h=20, )

    pdf.ln(12)

    pdf.output(pdf_file_path)
    print(f"Saved: {pdf_file_path}")

