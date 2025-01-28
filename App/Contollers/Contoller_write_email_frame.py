from email.message import EmailMessage
import os
import smtplib
from tkinter import messagebox
from Common import safe_print
import tkinter as tk
from Import import users


def toggle_selection_checkbox_people(user_selection_listbox, checkbox_people_var):
        if checkbox_people_var.get():
        # Select all items in the Listbox
            user_selection_listbox.select_set(0, tk.END)
        else:
        # Deselect all items in the Listbox
            user_selection_listbox.select_clear(0, tk.END)

def send_email_btn_pressed(subject_entry, body_entry, user_selection_listbox, progress_bar, label, users, login_gmail, login_password):
        selected_items = user_selection_listbox.curselection()  # Get selected users in the ListBox

        if selected_items:  # If some items are selected
            bad_signin_msg = ""
            failed_to_send_ppl_msg = ""
            sent_ppl_list = "\n"
            failed_ppl_list = "\n"
            selected_users_index = 0

            #login_gmail = self.gmail_entry.get()
            #login_password = self.password_entry.get()
            subject = subject_entry.get()
            body = body_entry.get("1.0", tk.END).strip()

            total_items = len(selected_items)
            progress_bar["maximum"] = total_items 

            # Loop over the selected items (selected indices)
            for index in selected_items:
                selected_users_index += 1
                #print("selected users index:", selected_users_index)
                user = users[index]  # Get the selected user object from the users list

                if user.email:  # Check if the user has an email address
                    pdf_file_path = f"{user.seria}{user.name}.pdf"
                    try:
                        # Attempt to send the email with the PDF attachment
                        send_email(user.email, pdf_file_path, subject, body, login_gmail, login_password)
                        
                        sent_ppl_list += f"{user.nr}: {user.email}\n"
                        safe_print(f"PDF file:{pdf_file_path} sent to {user.email}")
                    except Exception as e:
                        error_message = str(e)
                        safe_print(f"Failed to send:{pdf_file_path} to {user.email}: {e}")
                        
                        if "Username and Password not accepted" in error_message or "BadCredentials" in error_message:
                            bad_signin_msg = "Neteisingi prisijungimo duomenys. Patikrinkite gmail arba slaptažodį."
                            break
                        elif f"The recipient address <{user.email}> is not a valid RFC 5321 address":
                            
                            failed_ppl_list += f"{user.nr}: {user.email}\n"
                            # Generic error message for other failures
                            failed_to_send_ppl_msg = "Failai nebuvo nusiųsti šiais adresais:"

                progress_bar["value"] = selected_users_index  # Update the progress bar
                #self.master.update_idletasks()
                label.configure(text=f"Išsiųsta:{selected_users_index}/{total_items}")
                update_idletasks()

            # Show the appropriate message box based on success or failure
            if bad_signin_msg:
                messagebox.showerror("Klaida", bad_signin_msg)
            elif failed_to_send_ppl_msg:
                messagebox.showinfo("Nusiųsta", f"{failed_to_send_ppl_msg}\n {failed_ppl_list}\nTačiau buvo nusiųsti šiais:\n{sent_ppl_list}")

            else:
                messagebox.showinfo("Sėkmė!", f"PDF failai nusiųsti sėkmingai šiais adresais:{sent_ppl_list}")

            # Reset error output buffer
            self.error_output.truncate(0)  
            error_output.seek(0)
            progress_bar["value"] = 0
        else:
            # If no users were selected, show an error message
            messagebox.showerror("Klaida", "Prašome pasirinkti kam siųsti")

def send_email(to_email, pdf_path, subject, body, login_gmail, login_password):
    msg = EmailMessage()
    msg['Subject'] = subject
    msg['From'] = login_gmail
    msg['To'] = to_email
    msg.set_content(body)

    with open(pdf_path, 'rb') as f:
        file_data = f.read()
        file_name = os.path.basename(pdf_path)
    
    msg.add_attachment(file_data, maintype='application', subtype='pdf', filename=file_name)
    
    # Send the email
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(login_gmail, login_password)
        smtp.send_message(msg)

def update_user_listbox(box):
    box.delete(0, tk.END)
    for index, user in enumerate(users):
        box.insert(tk.END, f"{index+1}: {user.name}\n")