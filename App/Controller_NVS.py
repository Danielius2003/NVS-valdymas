from tkinter import filedialog
import customtkinter as ctk
import tkinter as tk
from Import import import_users, users

class Controller_NVS:
    def show_write_email_frame(self, import_frame, login_frame, write_email_frame):
        import_frame.place_forget()
        login_frame.place_forget()
        write_email_frame.place(relx=0.0, rely=0.0)

    def show_login_frame(self, import_frame, login_frame, write_email_frame):
        import_frame.place_forget()
        write_email_frame.place_forget()
        login_frame.place(relx=0.043, rely=0.192)

    def show_import_frame(self, import_frame, login_frame, write_email_frame):
        login_frame.place_forget()
        write_email_frame.place_forget()
        import_frame.place(relx=0.0, rely=0.0)

    def import_file(self, textbox):
        self.file_path = filedialog.askopenfilename(filetypes=[("Excel files", "*.xlsx;*.xls")])
        if self.file_path:
            textbox.delete(0, tk.END)
            import_users(self.file_path)

            for user in users:
                textbox.insert(tk.END, f"{user.nr}: {user.name_code}\n")