from User_class import User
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
    return cell.value

def import_users(file_path):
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
            "Tiekėjo atstovas": None,
            "Mokinio atstovas": None,
            "Gmail": None
        }

        actual_headers = [get_cell_value(cell) for cell in sheet[1]]
        for header in actual_headers:
            safe_print(f"actual headers:{header}")

        # Fuzzy match headers
        for key in headers.keys():
            match = process.extractOne(key, actual_headers, scorer=fuzz.token_sort_ratio)
            if match and match[1] > 70:  # Use a threshold of 80 for similarity
                headers[key] = actual_headers.index(match[0])

        # Check if all headers are found
        missing_headers = [key for key, value in headers.items() if value is None]
        if missing_headers:
            messagebox.showwarning("Įspėjimas", f"Trūksta šių stulpelių: {', '.join(missing_headers)}\nGrįžtama prie pradinių duomenų pozicijų:Nr, Data, Vardas Pavardė, Asmens kodas, Sutarties nr., Vieno iš tėvų vardas pavardė, Programa, 4. mokestis, 5. mokestis, 7. mokestis, Tiekėjo atstovas, Mokinio atstovas, Gmail")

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
            "Tiekėjo atsotvas": 10,
            "Mokinio atstovas": 11,
            "Gmail": 12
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
            date = (get_cell_value(row[headers["Data"]])).strftime("%Y-%m-%d")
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
            supplier = get_cell_value(row[headers["Tiekėjo atstovas"]])
            student_guardian = get_cell_value(row[headers["Mokinio atstovas"]])
            email = get_cell_value(row[headers["Gmail"]])
            # Create a new user object
            user = User(nr, date, name, code, invoice_nr, parents_name, program, price4, price4_in_words, price5, price5_in_words, price7, price7_in_words, supplier, student_guardian, email)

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
            if not supplier:
                missing_data_fields.append('Tiekėjo atstovas')
            if not student_guardian:
                missing_data_fields.append('Mokinio atsovas')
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
        
#import_users("C:/Users/bdani/NVS-valdymas/NVS DUOMENYS.xlsx")
