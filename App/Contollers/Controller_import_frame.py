from tkinter import filedialog
import customtkinter as ctk
import tkinter as tk
from Import import import_users, users


def import_file(textbox):
    file_path = filedialog.askopenfilename(filetypes=[("Excel files", "*.xlsx;*.xls")])
    if file_path:
        textbox.delete(0, tk.END)
        import_users(file_path)

        for user in users:
            textbox.insert(tk.END, f"{user.nr}: {user.name_code}\n")