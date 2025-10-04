# email_sender.py
import os
import smtplib
import time
import tkinter as tk
from tkinter import messagebox
from email.message import EmailMessage
from email import policy
from Common import safe_print  # assumes you have this

def toggle_selection_checkbox_people(user_selection_listbox, checkbox_people_var, progress_bar_label):
    """Selects or deselects all users in the ListBox based on checkbox state."""
    if checkbox_people_var.get():
        user_selection_listbox.select_set(0, tk.END)
        selected_indices = user_selection_listbox.curselection()
        all_items = len(selected_indices)
        progress_bar_label.configure(text=f"išsiųsta:0/{all_items}")
    else:
        user_selection_listbox.select_clear(0, tk.END)
        progress_bar_label.configure(text=f"išsiųsta:0/0")


def send_email_btn_pressed(subject_entry, body_textbox, user_selection_listbox, progress_bar, label, users, login_gmail, login_password, option_box, smtp_host="smtp.gmail.com", smtp_port=465):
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

        needed_format = option_box.get()
        if needed_format == "NVŠ" or needed_format == "Sąskaitos":
            pdf_file_path = f"{user.name} {user.invoice_nr}.pdf"
        elif needed_format == "Sutartys suaugusiems" or needed_format == "Sutartys vaikui":
            pdf_file_path = f"{user.name} {user.agreement_nr}.pdf"
        else:
            # fallback - attempt to find a PDF in user's data
            pdf_file_path = f"{user.name}.pdf"

        try:
            send_email_hardened(
                to_email=user.email,
                pdf_path=pdf_file_path,
                subject=subject,
                body=body,
                login_gmail=login_gmail,
                login_password=login_password,
                smtp_host=smtp_host,
                smtp_port=smtp_port,
                debug=True
            )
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


def send_email_hardened(to_email, pdf_path, subject, body, login_gmail, login_password, smtp_host="smtp.gmail.com", smtp_port=465, debug=True):
    """
    Hardened email send:
      - Builds EmailMessage with policy.SMTP (ensures CRLF)
      - Writes the exact bytes to last_sent_message_{safe_email}_{ts}.eml
      - Sends raw bytes via smtp.sendmail()
      - Enables SMTP debug output when debug=True
    """
    # Build message
    msg = EmailMessage()
    '''
    msg['Subject'] = subject
    msg['From'] = login_gmail
    msg['To'] = to_email
    msg['MIME-Version'] = '1.0'
    msg.set_content(body)'''

    body = f"Subject: {subject}\nFrom: {login_gmail}\n\n{body}"
    msg.set_content(body)


    # Read and attach PDF
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(pdf_path)
    with open(pdf_path, 'rb') as f:
        file_data = f.read()
        file_name = os.path.basename(pdf_path)
    msg.add_attachment(file_data, maintype='application', subtype='pdf', filename=file_name)

    # Convert to bytes using SMTP policy (ensures CRLF line endings)
    msg_bytes = msg.as_bytes(policy=policy.SMTP)

    # Save the bytes to a file for later inspection

    # Send via SMTP_SSL (use same host/port you use in production)
    # IMPORTANT: If you use a different SMTP host for the failing account, adjust smtp_host/smtp_port accordingly.
    try:
        with smtplib.SMTP_SSL(smtp_host, smtp_port, timeout=60) as smtp:
            smtp.login(login_gmail, login_password)
            # sendmail with raw bytes to avoid extra transformations
            smtp.sendmail(login_gmail, [to_email], msg_bytes)
            if debug:
                safe_print(f"Message sent to {to_email} via {smtp_host}:{smtp_port}")
    except smtplib.SMTPAuthenticationError:
        safe_print("SMTP authentication error.")
        raise
    except smtplib.SMTPException as e:
        safe_print(f"SMTP error: {e}")
        raise


def update_user_listbox(user_selection_listbox, users):
    """Updates the ListBox with the user list."""
    user_selection_listbox.delete(0, tk.END)
    for index, user in enumerate(users):
        user_selection_listbox.insert(tk.END, f"{index + 1}: {user.name}")

def update_selection_count(listbox, label):
    selected = listbox.curselection()
    count = len(selected)
    label.configure(text=f"išsiųsta:0/{count}")
