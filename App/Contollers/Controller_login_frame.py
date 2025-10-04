import customtkinter as ctk
import smtplib
from tkinter import messagebox
from Common import safe_print
def check_gmail_validity(gmail, password):
    print(f"login_gmail in login_user:{login_gmail}")
    try:
        # Attempt to connect to Gmail's SMTP server
        server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
        server.login(gmail, password)
        server.quit()  # Quit the server after a successful login
        return 1
    except smtplib.SMTPAuthenticationError:
        return 2
    except Exception as e:
        error_message = str(e)
        if "getaddrinfo failed" in error_message:
            print(f"Error: {e}")
            return 3

def login_user(password_entry, email_entry, label):
    global login_gmail, login_password
    login_gmail = email_entry.get()
    login_password = password_entry.get()
            
# Check if the email and password are valid
    if check_gmail_validity(login_gmail, login_password) == 2:
        messagebox.showerror("Klaida", "Neteisingi prisijungimo duomenys. Patikrinkite gmail arba slaptažodį.")
    elif check_gmail_validity(login_gmail, login_password) == 1:
        messagebox.showinfo("Sėkmė", "Prisijungimas sėkmingas!!")
        username = login_gmail.split("@")[0]
        main_user = f"Sveiki, {username}"
        label.configure(text=main_user)
        email_entry.delete(0, "end")
        password_entry.delete(0, "end")
    else:
        safe_print("No internet")
        messagebox.showerror("Klaida", "Nėra internetinio ryšio")

def toggle_selection_checkbox_password(checkbox_var, password_entry):
    if checkbox_var.get():
        password_entry.configure(show="")
    else:
        password_entry.configure(show="*")