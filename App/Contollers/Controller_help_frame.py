import os
from tkinter import messagebox
import pandas as pd

def generate_excel_example(excel_file_name):
    fail_msg = ""
    try:
        # Define the column headers as per your request
        columns = [
            "Nr", 
            "Data", 
            "Vardas Pavarde", 
            "Asmens kodas", 
            "Sutarties Nr.", 
            "Vieno is tevu vardas pavarde", 
            "Programa", 
            "4. mokestis", 
            "5. mokestis", 
            "7. mokestis", 
            "tiekejo atstovas", 
            "Mokinio atstovas", 
            "gmail"
        ]

        # Create an empty DataFrame with the specified column headers
        df = pd.DataFrame(columns=columns)

        # Define the file path
        output_file = f"{excel_file_name}.xlsx"

        # Check if the file already exists
        if os.path.exists(output_file):
            raise FileExistsError(f"File with the name '{output_file}' already exists.")


        # Save the DataFrame to an Excel file
        df.to_excel(output_file, index=False)
        print(f"Excel file '{output_file}' has been created with the specified headers.")

    except FileExistsError as e:
        fail_msg = "Klaida!"
        # Show an error message if the file already exists
        messagebox.showerror(fail_msg, str(e))
    except PermissionError as e:
        fail_msg = ""
        # Show an error message if there is a permission error (e.g., file is open)
        messagebox.showerror(fail_msg, "Failas yra atidarytas, uždarykite jį ir bandykite dar kartą.")
    except Exception as e:
        fail_msg = ""
        # Catch any other exceptions and display a generic error message
        messagebox.showerror(fail_msg, f"Įvyko klaida: {str(e)}")
    if not fail_msg:
        messagebox.showinfo("Sėkmė", f"Failas: {output_file} sukurtas")
