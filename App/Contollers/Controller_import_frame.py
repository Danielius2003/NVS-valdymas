from tkinter import filedialog, messagebox
import tkinter as tk
from Common import *
import Import
import PDF_creation


def import_file(textbox):
    file_path = filedialog.askopenfilename(filetypes=[("Excel files", "*.xlsx;*.xls")])
    if file_path:
        textbox.delete(0, tk.END)
        Import.import_users(file_path)

        for user in Import.users:
            print(f"user name in import frame:{user.name_code}\n")
            textbox.insert(tk.END, f"{user.nr}: {user.name_code}\n")

def generate_pdfs(users, export_progress_bar, label):
    custom_error_message = ''
    generated_pdf_list = "\n"
    failed_pdf_list = "\n"
    index = 0
    total_users = len(users)
    export_progress_bar["maximum"] = total_users
    
    for user in users:
        try:
            if is_valid(user):
                pdf_file_path = f"{user.name_code}.pdf"
                print(f"pdf file path in export func:{pdf_file_path}")
                PDF_creation.create_pdf(pdf_file_path, user)
                index += 1
                generated_pdf_list += f"{index}:{user.name_code}\n"
                #add_to_dict(generated_pdf_list, user.name + "\n")
            else:
                failed_pdf_list += user.name + "\n"
                #add_to_dict(failed_pdf_list, user.name + "\n")
                custom_error_message = "Klaida su kaikuriais duomenimis"
            
        except Exception as e:
            safe_print(f"Failed to create pdf for {user.name_code}: {e}")
            failed_pdf_list += user.name_code + "\n"
            generated_pdf_list = generated_pdf_list.replace(user.name_code + "\n", "")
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
    export_progress_bar["value"] = 0
    #label.configure(text="Processing Complete")
