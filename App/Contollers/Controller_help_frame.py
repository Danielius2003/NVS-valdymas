import os
from openpyxl import Workbook
from tkinter import messagebox

def generate_excel_example(xlsx_file_name):
    fail_msg = ""
    try:
        # Define the column headers
        columns = [
            "Nr", "Data", "Vardas Pavarde", "Asmens kodas", "Sutarties Nr.",
            "Vieno is tevu vardas pavarde", "Programa", "4. mokestis",
            "5. mokestis", "7. mokestis", "gmail"
        ]

        # Create a new Excel workbook and select the active sheet
        wb = Workbook()
        ws = wb.active

        # Write the column headers (first row) to the Excel sheet
        ws.append(columns)

        # Define the file path
        output_file = f"{xlsx_file_name}.xlsx"

        # Check if the file already exists
        if os.path.exists(output_file):
            raise FileExistsError(f"Failas '{output_file}' jau egzistuoja.")

        # Save the workbook to an Excel file
        wb.save(output_file)

        print(f"Excel failas '{output_file}' sukurtas")

    except FileExistsError as e:
        fail_msg = "Klaida!"
        # Show an error message if the file already exists
        messagebox.showerror(fail_msg, str(e))
    except PermissionError:
        fail_msg = ""
        # Show an error message if there is a permission error (e.g., file is open)
        messagebox.showerror(fail_msg, "Failas yra atidarytas, uždarykite jį ir bandykite dar kartą.")
    except Exception as e:
        fail_msg = ""
        # Catch any other exceptions and display a generic error message
        messagebox.showerror(fail_msg, f"Įvyko klaida: {str(e)}")

    if not fail_msg:
        messagebox.showinfo("Sėkmė", f"Failas: {output_file} sukurtas!")
