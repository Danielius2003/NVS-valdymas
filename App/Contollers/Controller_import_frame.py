from tkinter import filedialog, messagebox
import tkinter as tk
from Common import *
import Import
from PDF_frames import NVS_pdf
from PDF_frames import Invoice_pdf
from PDF_frames import Agreement_child_pdf
from PDF_frames import Agreement_grownup_pdf


def import_file(textbox, option_menu):
    file_path = filedialog.askopenfilename(filetypes=[("Excel files", "*.xlsx;*.xls")])
    if file_path:
        # Clear textbox
        textbox.delete("1.0", "end")

        # Import users from file
        Import.import_users(option_menu, file_path)

        # Insert imported users into textbox
        for user in Import.users:
            print(f"user name in import frame: {user.name}")
            textbox.insert("end", f"{user.nr}: {user.name}\n")


def generate_pdfs(users, export_progress_bar, label, option_menu):
    needed_pdf_format = option_menu.get()
    export_progress_bar["value"] = 0
    custom_error_message = ''
    generated_pdf_list = "\n"
    failed_pdf_list = "\n"
    index = 0
    total_users = len(users)
    export_progress_bar["maximum"] = total_users
    
    for user in users:
        try:
            if is_valid(user):
                if needed_pdf_format == "NVŠ":
                    pdf_file_path = f"{user.name} {user.invoice_nr}.pdf"
                    NVS_pdf.create_nvs_pdf(pdf_file_path, user)

                elif needed_pdf_format == "Sutartys vaikui":
                    pdf_file_path = f"{user.name} {user.agreement_nr}.pdf"
                    Agreement_child_pdf.create_agreement_pdf_child(pdf_file_path, user)
                    
                elif needed_pdf_format == "Sutartys suaugusiems":
                    pdf_file_path = f"{user.name} {user.agreement_nr}.pdf"
                    print("grownup")
                    Agreement_grownup_pdf.create_agreement_pdf_grownup(pdf_file_path, user)

                elif needed_pdf_format == "Sąskaitos":
                    pdf_file_path = f"{user.name} {user.invoice_nr}.pdf"
                    print(f"pdf_file_path: {pdf_file_path}")
                    Invoice_pdf.create_invoice_pdf(pdf_file_path, user)
                index += 1
                generated_pdf_list += f"{index}:{user.name}\n"
                #add_to_dict(generated_pdf_list, user.name + "\n")
            else:
                failed_pdf_list += user.name + "\n"
                #add_to_dict(failed_pdf_list, user.name + "\n")
                custom_error_message = "Klaida su kaikuriais duomenimis"
            
        except Exception as e:
            safe_print(f"Failed to create pdf for {user.name}: {e}")
            failed_pdf_list += user.name + "\n"
            generated_pdf_list = generated_pdf_list.replace(user.name + "\n", "")
            custom_error_message = "Klaida su duomenimis, peržiūrėkite juos"
        
        # Update progress bar value
        export_progress_bar["value"] = index
        export_progress_bar.update()
        
        # Update label with percentage
        percentage = (index / total_users) * 100
        label.configure(text=f"Processing: {index}/{total_users} ({percentage:.2f}%)")
        
        # Refresh the progress bar and label to reflect updates
        export_progress_bar.update()
        label.master.update_idletasks()

    # After processing, show the result message
    if custom_error_message:
        messagebox.showerror("Klaida", f"{custom_error_message}\nPDF failai nesukurti šiems žmonėms:{failed_pdf_list}\nSukurti šiems žmonėms:{generated_pdf_list}")
    else:
        messagebox.showinfo("Sėkmė!", f"PDF failai sukurti sėkmingai šiems žmonėms:{generated_pdf_list}")

    # Reset progress bar after completion
    #label.configure(text="Processing Complete")
