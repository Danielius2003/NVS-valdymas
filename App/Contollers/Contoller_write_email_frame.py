from email.message import EmailMessage
import os
import smtplib
import tkinter as tk
from tkinter import messagebox
from Common import safe_print


def toggle_selection_checkbox_people(user_selection_listbox, checkbox_people_var):
    """Selects or deselects all users in the ListBox based on checkbox state."""
    if checkbox_people_var.get():
        user_selection_listbox.select_set(0, tk.END)
    else:
        user_selection_listbox.select_clear(0, tk.END)


def send_email_btn_pressed(subject_entry, body_textbox, user_selection_listbox, progress_bar, label, users, login_gmail, login_password):
    """Handles sending emails with PDF attachments to selected users."""
    progress_bar["value"] = 0

    selected_items = user_selection_listbox.curselection()  # Get selected users in the ListBox

    if not selected_items:
        messagebox.showerror("Klaida", "Prašome pasirinkti kam siųsti")
        return

    bad_signin_msg = ""
    failed_to_send_ppl_msg = ""
    no_login_msg = ""
    sent_ppl_list = "\n"
    failed_ppl_list = "\n"

    subject = subject_entry.get()
    body = body_textbox.get("1.0", tk.END).strip()

    total_items = len(selected_items)
    progress_bar["maximum"] = total_items

    for selected_users_index, index in enumerate(selected_items, start=1):
        user = users[index]  # Get the selected user object

        if not user.email:
            continue  # Skip if no email

        pdf_file_path = f"{user.name} {user.invoice_nr}.pdf"
        
        try:
            send_email(user.email, pdf_file_path, subject, body, login_gmail, login_password)
            sent_ppl_list += f"{user.nr}: {user.email}\n"
            safe_print(f"PDF file: {pdf_file_path} sent to {user.email}")

        except AttributeError as e:
            # Catch missing login credentials
            safe_print(f"Login error: {e}")
            no_login_msg = "Prašome iš pirmo prisijungti prie gmail"
            break

        except smtplib.SMTPAuthenticationError:
            # Handle Gmail authentication failure
            bad_signin_msg = "Neteisingi prisijungimo duomenys. Patikrinkite gmail arba slaptažodį."
            break

        except smtplib.SMTPException as e:
            # Catch general SMTP errors
            safe_print(f"SMTP error occurred: {e}")
            failed_ppl_list += f"{user.nr}: {user.email}\n"
            failed_to_send_ppl_msg = "Failai nebuvo nusiųsti šiais adresais:"

        except FileNotFoundError:
            # Catch missing PDF files
            safe_print(f"Error: PDF file {pdf_file_path} not found.")
            failed_ppl_list += f"{user.nr}: {user.email}\n"
            failed_to_send_ppl_msg = "Failai nebuvo nusiųsti šiais adresais:"

        except Exception as e:
            # Catch unexpected errors
            safe_print(f"Unexpected error: {e}")
            failed_ppl_list += f"{user.nr}: {user.email}\n"
            failed_to_send_ppl_msg = "Failai nebuvo nusiųsti šiais adresais:"

        # Update progress bar
        progress_bar["value"] = selected_users_index
        label.configure(text=f"Išsiųsta: {selected_users_index}/{total_items}")
        label.master.update_idletasks()
        progress_bar.update()  # Ensure UI updates properly

    # Show appropriate message box based on success or failure
    if no_login_msg:
        messagebox.showerror("Klaida!", no_login_msg)
    elif bad_signin_msg:
        messagebox.showerror("Klaida", bad_signin_msg)
    elif failed_to_send_ppl_msg:
        messagebox.showinfo("Nusiųsta", f"{failed_to_send_ppl_msg}\n {failed_ppl_list}\nTačiau buvo nusiųsti šiais:\n{sent_ppl_list}")
    else:
        messagebox.showinfo("Sėkmė!", f"PDF failai nusiųsti sėkmingai šiais adresais: {sent_ppl_list}")



def send_email(to_email, pdf_path, subject, body, login_gmail, login_password):
    """Sends an email with a PDF attachment."""
    print(f"email in send_email:{login_gmail}")
    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = login_gmail
    msg["To"] = to_email
    msg.set_content(body)

    try:
        with open(pdf_path, "rb") as f:
            file_data = f.read()
            file_name = os.path.basename(pdf_path)

        msg.add_attachment(file_data, maintype="application", subtype="pdf", filename=file_name)

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(login_gmail, login_password)
            smtp.send_message(msg)
    except FileNotFoundError:
        safe_print(f"Error: PDF file {pdf_path} not found.")
        raise
    except smtplib.SMTPException as e:
        safe_print(f"SMTP error occurred: {e}")
        raise


def update_user_listbox(user_selection_listbox, users):
    print("debug")
    """Updates the ListBox with the user list."""
    user_selection_listbox.delete(0, tk.END)
    for index, user in enumerate(users):
        print(f"user name in selection:{user.name}\n")
        user_selection_listbox.insert(tk.END, f"{index + 1}: {user.name}")

def toggle_selection_checkbox_people(user_selection_listbox, checkbox_people_var):
    if checkbox_people_var.get():
    # Select all items in the Listbox
        user_selection_listbox.select_set(0, tk.END)
    else:
    # Deselect all items in the Listbox
        user_selection_listbox.select_clear(0, tk.END)
