from Users import nvs_user
from Users import agreement_user_child
from Users import invoice_user
from Users import agreement_user_grownup
from Common import safe_print
from fuzzywuzzy import fuzz, process
from num2words import num2words
import openpyxl
from tkinter import messagebox
users=[]

def number_to_words(number):
        if number is None:
            return "nulis"
        try:
            number = int(number)
        except ValueError:
            return "nulis"
        
        euros = int(number)

        euros_words = num2words(euros, lang='lt')

        if euros == 100:
            euros_words = "šimtas"
        elif 100 < euros < 200:
            euros_words = euros_words.replace("vienas šimtas", "šimtas")

        return euros_words

def get_cell_value(cell):
    return cell.value if cell.value is not None else ""

def import_users(option_box, file_path):
    user_pdf_choice = option_box.get()

    if user_pdf_choice == "NVŠ":
        NVS_import_users(file_path)
    elif user_pdf_choice == "Sutartys vaikui":
        agreement_import_users_child(file_path)
    elif user_pdf_choice == "Sutartys suaugusiems":
        agreement_import_users_grownup(file_path)
    elif user_pdf_choice == "Sąskaitos":
        Invoice_import_users(file_path)

def NVS_import_users(file_path):
    counter = 0
    users.clear()  # Clear the existing list of users before importing new ones
    
    missing_data_users = []
    try:  # List to hold users with missing data
    #try:
        workbook = openpyxl.load_workbook(file_path, data_only=True)
        sheet = workbook.active  # Get the first sheet

        headers = {
            "Nr": None,
            "Data": None,
            "Vardas Pavardė": None,
            "Asmens kodas": None,
            "Sutarties nr.": None,
            "Vieno iš tėvų vardas pavardė": None,
            "Programa": None,
            "4. mokestis": None,
            "5. mokestis": None,
            "7. mokestis": None,
            "Gmail": None
        }

        actual_headers = [get_cell_value(cell) for cell in sheet[1]]
        for header in actual_headers:
            safe_print(f"actual headers:{header}")

        # Fuzzy match headers
        for key in headers.keys():
            match = process.extractOne(key, actual_headers, scorer=fuzz.token_sort_ratio)
            if match and match[1] > 50:  # Use a threshold of 80 for similarity
                headers[key] = actual_headers.index(match[0])

        # Check if all headers are found
        missing_headers = [key for key, value in headers.items() if value is None]
        if missing_headers:
            messagebox.showwarning("Įspėjimas", f"Trūksta šių stulpelių: {', '.join(missing_headers)}\nGrįžtama prie pradinių duomenų pozicijų:Nr, Data, Vardas Pavardė, Asmens kodas, Sutarties nr., Vieno iš tėvų vardas pavardė, Programa, 4. mokestis, 5. mokestis, 7. mokestis, Gmail")

        # Default columns if headers are not found
        default_columns = {
            "Nr": 0,
            "Data": 1,
            "Vardas Pavarde": 2,
            "Asmens kodas": 3,
            "Sutarties nr.": 4,
            "Vieno iš tėvų vardas pavardė": 5,
            "Programa": 6,
            "4. mokestis": 7,
            "5. mokestis": 8,
            "7. mokestis": 9,
            "Gmail": 10
        }

        # Use default columns if headers are missing
        for key, value in headers.items():
            if value is None:
                headers[key] = default_columns[key]

        # Start processing from the second row
        for row in sheet.iter_rows(min_row=2):
            counter += 1
            print(f"count:{counter}")
            # Skip completely blank rows
            if not any(get_cell_value(cell) for cell in row):
                continue

            # Extract data based on the found headers or default columns
            nr = get_cell_value(row[headers["Nr"]])
            safe_print(f"the number is:{nr}")
            date = (get_cell_value(row[headers["Data"]]))
            safe_print(f"data is:{date}")
            name = get_cell_value(row[headers["Vardas Pavardė"]])
            safe_print(f"the name is:{name}")
            code = get_cell_value(row[headers["Asmens kodas"]])
            safe_print(f"code is:{code}")
            invoice_nr = get_cell_value(row[headers["Sutarties nr."]])
            safe_print(f"invoice nr is:{invoice_nr}")
            parents_name = get_cell_value(row[headers["Vieno iš tėvų vardas pavardė"]])
            program = get_cell_value(row[headers["Programa"]])
            price4 = get_cell_value(row[headers["4. mokestis"]])
            price4_in_words = number_to_words(price4)
            safe_print(f"price4 in words:{price4_in_words}")
            price5 = get_cell_value(row[headers["5. mokestis"]])
            price5_in_words = number_to_words(price5)
            price7 = get_cell_value(row[headers["7. mokestis"]])
            price7_in_words = number_to_words(price7)
            email = get_cell_value(row[headers["Gmail"]])
            # Create a new user object
            user = nvs_user.NVS_User(nr, date, name, code, invoice_nr, parents_name, program, price4, price4_in_words, price5, price5_in_words, price7, price7_in_words, email)

            # Check for missing data and add to missing_data_users list
            missing_data_fields = []
            if not nr:
                missing_data_fields.append('Nr')
            if not date:
                missing_data_fields.append('Data')
            if not name:
                missing_data_fields.append('Vardas Pavardė')
            if not code:
                missing_data_fields.append('Asmens kodas')
            if not invoice_nr:
                missing_data_fields.append('Sutarties nr.')
            if not parents_name:
                missing_data_fields.append('Vieno iš tėvų vardas pavardė')
            if not program:
                missing_data_fields.append('Programa')
            if not price4:
                missing_data_fields.append('4. mokestis')
            if not price5:
                missing_data_fields.append('5. mokestis')
            if not price7:
                missing_data_fields.append('7. mokestis')
            if not email:
                missing_data_fields.append('Gmail')

            if missing_data_fields:
                missing_data_users.append((user, missing_data_fields))
            else:
                users.append(user)  # Only add to users if all required fields are filled
                
            # After importing, inform the user about missing data
        if missing_data_users:
            missing_info = "\n".join(
                [f"Žmogui nr: {user.nr}, trūkta: {', '.join(fields)}" for user, fields in missing_data_users]
            )
            messagebox.showerror("Duomenų trūkumas", f"Kai kuriem žmonėm trūksta duomenų:\n{missing_info}")
        else:
            messagebox.showinfo("Importavimas sėkmingas", "Visi duomenys buvo rasti ir importuoti")

    except Exception as e:
        messagebox.showerror("Error", f"{e}")
    '''for user in users:
        safe_print(f"Imported Data - Data: {user.date}, Number:{user.nr}, Name: {user.name_code}, Price: {user.parents_name}, "
                   f"Program: {user.program}, price4: {user.price4}, price4 in words: {user.price4_in_words}, price5: {user.price5}, "
                   f"price 5 in words: {user.price5_in_words}, price7: {user.price7}, price7 in words: {user.price7_in_words}, supplier: {user.supplier}, "
                   f"Sign: {user.sign}, student guardian: {user.student_guardian}, gmail: {user.email}"
                )  '''
        
def agreement_import_users_child(file_path):
    counter = 0
    users.clear()  # Clear the existing list of users before importing new ones
    
    missing_data_users = []
    try:  # List to hold users with missing data
    #try:
        workbook = openpyxl.load_workbook(file_path, data_only=True)
        sheet = workbook.active  # Get the first sheet

        headers = {
            "Nr": None,
            "Sutarties NR": None,
            "Mokinys Vardas Pavardė": None,
            "Punktas 1.1": None,
            "Punktas 3.1": None,
            "Atstovas Vardas,pavardė":None,
            "tel.nr": None,
            "El.paštas": None,
            "Lankoma grupė": None
        }

        actual_headers = [get_cell_value(cell) for cell in sheet[1]]
        for header in actual_headers:
            safe_print(f"actual headers:{header}")

        # Fuzzy match headers
        for key in headers.keys():
            match = process.extractOne(key, actual_headers, scorer=fuzz.token_sort_ratio)
            if match and match[1] > 50:  # Use a threshold of 80 for similarity
                headers[key] = actual_headers.index(match[0])

        # Check if all headers are found
        missing_headers = [key for key, value in headers.items() if value is None]
        if missing_headers:
            messagebox.showwarning("Įspėjimas", f"Trūksta šių stulpelių: {', '.join(missing_headers)}\nGrįžtama prie pradinių duomenų pozicijų:Nr, Data, Vardas Pavardė, Sutarties nr., Vieno iš tėvų vardas pavardė, Gmail")

        # Default columns if headers are not found
        default_columns = {
            "Nr": 0,
            "Sutarties nr.": 1,
            "Mokinys Vardas Pavardė": 2,
            "Punktas 1.1": 3,
            "Punktas 3.1": 4,
            "Vardas,pavarde": 5,
            "tel.nr": 6,
            "El.paštas": 7,
            "Lankoma grupė": 8
        }

        # Use default columns if headers are missing
        for key, value in headers.items():
            if value is None:
                headers[key] = default_columns[key]

        # Start processing from the second row
        for row in sheet.iter_rows(min_row=2):
            counter += 1
            print(f"count:{counter}")
            # Skip completely blank rows
            if not any(get_cell_value(cell) for cell in row):
                continue

            # Extract data based on the found headers or default columns
            nr = get_cell_value(row[headers["Nr"]])
            safe_print(f"the number is:{nr}")
            agreement_nr = (get_cell_value(row[headers["Sutarties NR"]]))
            safe_print(f"agreement nr is: {agreement_nr}")
            name = get_cell_value(row[headers["Mokinys Vardas Pavardė"]])
            safe_print(f"the name is:{name}")
            point1_1 = get_cell_value(row[headers["Punktas 1.1"]])
            safe_print(f"point 1.1 is:{agreement_nr}")
            point3_1 = get_cell_value(row[headers["Punktas 3.1"]])
            parents_name = get_cell_value(row[headers["Atstovas Vardas,pavardė"]])
            phone = get_cell_value(row[headers["tel.nr"]])
            print(f"phone: {phone}")
            email = get_cell_value(row[headers["El.paštas"]])
            group = get_cell_value(row[headers["Lankoma grupė"]])
            # Create a new user object
            user = agreement_user_child.Agreement_User_Child(nr=nr, agreement_nr=agreement_nr, name=name, point1_1=point1_1, point3_1=point3_1, parents_name=parents_name, phone=phone, email=email, group=group)
            print("sukurtas vaikas")
            # Check for missing data and add to missing_data_users list
            missing_data_fields = []
            if not nr:
                missing_data_fields.append('Nr')
            if not name:
                missing_data_fields.append('Mokinys Vardas Pavardė')
            if not agreement_nr:
                missing_data_fields.append('Sutarties nr.')
            if not point1_1:
                missing_data_fields.append('Punktas 1.1')
            if not point3_1:
                missing_data_fields.append('Punktas 3.1')
            if not parents_name:
                missing_data_fields.append('Atstovas vardas, pavardė')
            if not phone:
                missing_data_fields.append('Tel.Nr')
            if not email:
                missing_data_fields.append('El. paštas')
            if not group:
                missing_data_fields.append('Lankoma grupe')

            if missing_data_fields:
                missing_data_users.append((user, missing_data_fields))
            else:
                users.append(user)  # Only add to users if all required fields are filled
                
            # After importing, inform the user about missing data
        if missing_data_users:
            missing_info = "\n".join(
                [f"Žmogui nr: {user.nr}, trūkta: {', '.join(fields)}" for user, fields in missing_data_users]
            )
            messagebox.showerror("Duomenų trūkumas", f"Kai kuriem žmonėm trūksta duomenų:\n{missing_info}")
        else:
            messagebox.showinfo("Importavimas sėkmingas", "Visi duomenys buvo rasti ir importuoti")

    except Exception as e:
        messagebox.showerror("Error", f"{e}")

def agreement_import_users_grownup(file_path):
    counter = 0
    users.clear()  # Clear the existing list of users before importing new ones
    
    missing_data_users = []
    try:  # List to hold users with missing data
    #try:
        workbook = openpyxl.load_workbook(file_path, data_only=True)
        sheet = workbook.active  # Get the first sheet

        headers = {
            "Nr": None,
            "Sutarties nr.": None,
            "Megėjas Vardas Pavardė": None,
            "Punktas 1.1": None,
            "Punktas 3.1": None,
            "tel.nr": None,
            "El.paštas": None,
            "Lankoma grupė": None
        }

        actual_headers = [get_cell_value(cell) for cell in sheet[1]]
        for header in actual_headers:
            safe_print(f"actual headers:{header}")

        # Fuzzy match headers
        for key in headers.keys():
            match = process.extractOne(key, actual_headers, scorer=fuzz.token_sort_ratio)
            if match and match[1] > 50:  # Use a threshold of 80 for similarity
                headers[key] = actual_headers.index(match[0])

        # Check if all headers are found
        missing_headers = [key for key, value in headers.items() if value is None]
        if missing_headers:
            messagebox.showwarning("Įspėjimas", f"Trūksta šių stulpelių: {', '.join(missing_headers)}\nGrįžtama prie pradinių duomenų pozicijų:Nr, Data, Vardas Pavardė, Sutarties nr., Vieno iš tėvų vardas pavardė, Gmail")

        # Default columns if headers are not found
        default_columns = {
            "Nr": 0,
            "Sutarties nr.": 1,
            "Megėjas Vardas Pavardė": 2,
            "Punktas 1.1": 3,
            "Punktas 3.1": 4,
            "tel.nr": 5,
            "El.paštas": 6,
            "Lankoma grupė": 7
        }

        # Use default columns if headers are missing
        for key, value in headers.items():
            if value is None:
                headers[key] = default_columns[key]

        # Start processing from the second row
        for row in sheet.iter_rows(min_row=2):
            counter += 1
            print(f"count:{counter}")
            # Skip completely blank rows
            if not any(get_cell_value(cell) for cell in row):
                continue

            # Extract data based on the found headers or default columns
            nr = get_cell_value(row[headers["Nr"]])
            safe_print(f"the number is:{nr}")
            agreement_nr = (get_cell_value(row[headers["Sutarties nr."]]))
            name = get_cell_value(row[headers["Megėjas Vardas Pavardė"]])
            safe_print(f"the name is:{name}")
            point1_1 = get_cell_value(row[headers["Punktas 1.1"]])
            safe_print(f"invoice nr is:{agreement_nr}")
            point3_1 = get_cell_value(row[headers["Punktas 3.1"]])
            phone = get_cell_value(row[headers["tel.nr"]])
            email = get_cell_value(row[headers["El.paštas"]])
            group = get_cell_value(row[headers["Lankoma grupė"]])
            # Create a new user object
            user = agreement_user_grownup.Agreement_User_Grownup(nr=nr, name=name, agreement_nr=agreement_nr, point1_1=point1_1, point3_1=point3_1, phone=phone, email=email, group=group)
            print("sukurtas suauges")
            # Check for missing data and add to missing_data_users list
            missing_data_fields = []
            if not nr:
                missing_data_fields.append('Nr')
            if not name:
                missing_data_fields.append('Megėjas Vardas Pavardė')
            if not agreement_nr:
                missing_data_fields.append('Sutarties nr.')
            if not point1_1:
                missing_data_fields.append('Punktas 1.1')
            if not point3_1:
                missing_data_fields.append('Punktas 3.1')
            if not phone:
                missing_data_fields.append('Tel.Nr')
            if not email:
                missing_data_fields.append('El. paštas')
            if not group:
                missing_data_fields.append('Lankoma grupe')

            if missing_data_fields:
                missing_data_users.append((user, missing_data_fields))
            else:
                users.append(user)  # Only add to users if all required fields are filled
                
            # After importing, inform the user about missing data
        if missing_data_users:
            missing_info = "\n".join(
                [f"Žmogui nr: {user.nr}, trūkta: {', '.join(fields)}" for user, fields in missing_data_users]
            )
            messagebox.showerror("Duomenų trūkumas", f"Kai kuriem žmonėm trūksta duomenų:\n{missing_info}")
        else:
            messagebox.showinfo("Importavimas sėkmingas", "Visi duomenys buvo rasti ir importuoti")

    except Exception as e:
        messagebox.showerror("Error", f"{e}")

def Invoice_import_users(file_path):
    counter = 0
    users.clear()  # Clear the existing list of users before importing new ones
    
    missing_data_users = []
    try:  # List to hold users with missing data
    #try:
        workbook = openpyxl.load_workbook(file_path, data_only=True)
        sheet = workbook.active  # Get the first sheet

        header_aliases = {
            "Nr": ["Nr", "Numeris", "No"],
            "Pirkėjas": ["Pirkėjas", "Pirkejas", "Vardas, pavarde", "Vardas Pavarde", "vardas, pavarde", "vardas"],
            "Kaina": ["Kaina", "Price", "Suma", "Eur"],
            "Serija": ["Serija", "Serijos nr", "Series", "Saskaitos"],
            "Pavadinimas": ["Pavadinimas", "Prekė", "Produktas"],
            "Gmail": ["Gmail", "El. paštas", "Email", "E-mail"]
        }


        actual_headers = [get_cell_value(cell) for cell in sheet[1]]
        for header in actual_headers:
            safe_print(f"actual headers:{header}")

        headers = {key: None for key in header_aliases}

        for canonical_key, aliases in header_aliases.items():
            best_match = None
            best_score = 0

            for alias in aliases:
                match = process.extractOne(
                    alias,
                    actual_headers,
                    scorer=fuzz.token_sort_ratio
                )

                if match and match[1] > best_score:
                    best_match = match
                    best_score = match[1]

            if best_match and best_score > 60:  # threshold
                headers[canonical_key] = actual_headers.index(best_match[0])


        # Check if all headers are found
        missing_headers = [key for key, value in headers.items() if value is None]
        if missing_headers:
            messagebox.showwarning("Įspėjimas", f"Trūksta šių stulpelių: {', '.join(missing_headers)}\nGrįžtama prie pradinių duomenų pozicijų:Nr, Data, Vardas Pavardė, Sutarties nr., Vieno iš tėvų vardas pavardė, Gmail")

        # Default columns if headers are not found
        default_columns = {
            "Nr": 0,
            "Pirkėjas": 1,
            "Kaina": 2,
            "Serija": 3,
            "Pavadinimas": 4,
            "Gmail": 5
        }

        # Use default columns if headers are missing
        for key, value in headers.items():
            if value is None:
                headers[key] = default_columns[key]

        # Start processing from the second row
        for row in sheet.iter_rows(min_row=2):
            counter += 1
            print(f"count:{counter}")
            # Skip completely blank rows
            if not any(get_cell_value(cell) for cell in row):
                continue

            # Extract data based on the found headers or default columns
            nr = get_cell_value(row[headers["Nr"]])
            safe_print(f"the number is:{nr}")
            name = (get_cell_value(row[headers["Pirkėjas"]]))
            safe_print(f"name is:{name}")
            price = get_cell_value(row[headers["Kaina"]])
            safe_print(f"the price is:{price}")
            sum_in_words = number_to_words(price)
            print(f"sum in words: {sum_in_words}")
            invoice_nr = get_cell_value(row[headers["Serija"]])
            safe_print(f"invoice nr is:{invoice_nr}")
            for_what = get_cell_value(row[headers["Pavadinimas"]])
            email = get_cell_value(row[headers["Gmail"]])
            # Create a new user object
            user = invoice_user.Invoice_User(nr, name, price, sum_in_words, invoice_nr, for_what, email)

            # Check for missing data and add to missing_data_users list
            missing_data_fields = []
            if not nr:
                missing_data_fields.append('Nr')
            if not name:
                missing_data_fields.append('Pirkėjas')
            if not price:
                missing_data_fields.append('Kaina')
            if not invoice_nr:
                missing_data_fields.append('Serija')
            if not for_what:
                missing_data_fields.append('Pavadinimas')
            if not email:
                missing_data_fields.append('Gmail')

            if missing_data_fields:
                missing_data_users.append((user, missing_data_fields))
            else:
                users.append(user)  # Only add to users if all required fields are filled
                
            # After importing, inform the user about missing data
        if missing_data_users:
            missing_info = "\n".join(
                [f"Žmogui nr: {user.nr}, trūkta: {', '.join(fields)}" for user, fields in missing_data_users]
            )
            messagebox.showerror("Duomenų trūkumas", f"Kai kuriem žmonėm trūksta duomenų:\n{missing_info}")
        else:
            messagebox.showinfo("Importavimas sėkmingas", "Visi duomenys buvo rasti ir importuoti")

    except Exception as e:
        messagebox.showerror("Error", f"{e}")