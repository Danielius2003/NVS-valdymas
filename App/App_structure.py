#Made by Danielius Beržanskis
#Version 1.0
#2025-02-14
import ctypes
import locale
import customtkinter as ctk
import tkinter as tk
from Contollers.Controller_NVS import *
from Contollers.Contoller_write_email_frame import *
from Contollers.Controller_import_frame import *
from Contollers import Controller_login_frame
#from Contollers.Controller_login_frame import login_gmail, login_password
from tkinter import ttk
from Contollers.Controller_help_frame import *
import Common
import Import

ctypes.windll.shcore.SetProcessDpiAwareness(1)
#locale.setlocale(locale.LC_ALL, 'lt_LT.UTF-8')

class NVS_valdymas:
    def __init__(self, top):
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")
        super().__init__()
        self.top = top
        top.geometry("700x400")
        top.minsize(120, 1)
        top.maxsize(1540, 600)
        top.resizable(1,  1)
        top.title("NVS valdymas")

# main frame to hold everything
        self.main_frame = ctk.CTkFrame(self.top, width=460, height=420)
        self.main_frame.place(relx=0.0, rely=0.0, relheight=1.01, relwidth=0.743)

        # Create Labels
        self.username_label = ctk.CTkLabel(self.main_frame, text="", width=35, height=23, font=("Roboto", 12))
        self.username_label.place(relx=0.05, rely=0.157, anchor='w')

        self.app_name_label = ctk.CTkLabel(self.main_frame, text="NVS valdymas", width=138, height=22, font=("Roboto", 24))
        self.app_name_label.place(relx=0.018, rely=0.08, anchor='w')

        # Menu frame using CTk
        self.menu_frame = ctk.CTkFrame(self.main_frame, width=170, height=307)
        self.menu_frame.place(relx=0.01, rely=0.223)

# Menu buttons
        self.menu_import_btn = ctk.CTkButton(self.menu_frame, text="IMPORTUOTI", command=lambda:show_import_frame(self.import_frame, self.login_frame, self.write_email_frame, self.help_frame, self.menu_import_btn, self.all_menu_buttons), width=157, height=50)
        self.menu_import_btn.place(relx=0.05, rely=0.05)

        self.menu_login_btn = ctk.CTkButton(self.menu_frame, text="PRISIJUNGIMAS", command=lambda:show_login_frame(self.import_frame, self.login_frame, self.write_email_frame, self.help_frame, self.menu_login_btn, self.all_menu_buttons), width=157, height=50)
        self.menu_login_btn.place(relx=0.05, rely=0.230)

        self.menu_write_email_btn = ctk.CTkButton(self.menu_frame, text="RAŠYTI LAIŠKĄ", command=lambda:show_write_email_frame(self.import_frame, self.login_frame, self.write_email_frame, self.help_frame, self.user_selection_listbox, self.menu_write_email_btn, self.all_menu_buttons), width=157, height=50)
        self.menu_write_email_btn.place(relx=0.05, rely=0.405)

        self.menu_help_btn = ctk.CTkButton(self.menu_frame, text="PAGALBA", command=lambda:show_help_frame(self.import_frame, self.login_frame, self.write_email_frame, self.help_frame, self.menu_help_btn, self.all_menu_buttons), width=157, height=50)
        self.menu_help_btn.place(relx=0.05, rely=0.585)

        self.night_mode_var = ctk.IntVar(value=1)
        self.menu_night_mode_checkbtn = ctk.CTkCheckBox(self.menu_frame, text="NAKTINIS RĖŽIMAS", variable=self.night_mode_var, command=lambda:night_mode_pressed(self.night_mode_var))
        self.menu_night_mode_checkbtn.place(relx=0.063, rely=0.750, relheight=0.184, relwidth=0.975)

        self.version = ctk.CTkLabel(self.menu_frame, text = "Versija: 1.1", font = ("Roboto", 8))
        self.version.place(relx=0.05, rely=0.88)

        self.version = ctk.CTkLabel(self.menu_frame, text = "Kūrėjas: Danielius Beržanskis", font = ("Roboto", 8))
        self.version.place(relx=0.05, rely=0.94)


        self.all_menu_buttons = [self.menu_login_btn, self.menu_write_email_btn, self.menu_help_btn, self.menu_import_btn]

        set_active_button(self.menu_import_btn, self.all_menu_buttons)

# Main content area
        self.main_frame_content = ctk.CTkFrame(self.top)
        self.main_frame_content.place(relx=0.275, rely=-0.01, relheight=1.5, relwidth=1.5)

        self.user_choice_option_menu = ctk.CTkOptionMenu(self.main_frame_content, values=["Sąskaitos", "NVŠ", "Sutartys vaikui", "Sutartys suaugusiems"])
        self.user_choice_option_menu.place(relx=0.022, rely=0.025)

        self.user_choice_label = ctk.CTkLabel(self.main_frame_content, text="Pasirinkite norimą PDF formatą")
        self.user_choice_label.place(relx=0.16, rely=0.025)

# Import frame
        self.import_frame = ctk.CTkFrame(self.main_frame_content, width=457, height=301)
        self.import_frame.place(relx=0.022, rely=0.096)

        self.generate_pdf_progressbar = ttk.Progressbar(self.import_frame, orient="horizontal", length=230, mode="determinate")
        self.generate_pdf_progressbar.place(relx=0.450, rely=0.754)

        self.generate_pdf_label = ctk.CTkLabel(self.import_frame, text=f"sugeneruota:0/{len(Import.users)}", width=114, height=21)
        self.generate_pdf_label.place(relx=0.556, rely=0.852)

        self.generate_pdf_btn = ctk.CTkButton(self.import_frame, text="GENERUOTI PDF", command=lambda:generate_pdfs(Import.users, self.generate_pdf_progressbar, self.generate_pdf_label, self.user_choice_option_menu), width=97, height=26)
        self.generate_pdf_btn.place(relx=0.046, rely=0.754)

        self.inside_import_frame = ctk.CTkFrame(self.import_frame, width=440, height=188)
        self.inside_import_frame.place(relx=0.023, rely=0.033)

        self.imported_users_textbox = ctk.CTkTextbox(self.inside_import_frame, width=25, height=10)
        self.imported_users_textbox.place(relx=0.376, rely=0.052, relheight=0.88, relwidth=0.573)

        self.import_label = ctk.CTkLabel(self.inside_import_frame, text="PASIRINKITE EXCEL FAILĄ:", width=141, height=21)
        self.import_label.place(relx=0.024, rely=0.204)

        self.import_btn = ctk.CTkButton(self.inside_import_frame, text="IMPORTUOTI", command=lambda: import_file(self.imported_users_textbox, self.user_choice_option_menu), width=87, height=26)
        self.import_btn.place(relx=0.096, rely=0.471)
# Write email frame
        self.write_email_frame = ctk.CTkFrame(self.main_frame_content, width=426, height=420)

        # Body frame within write_email_frame
        self.body_frame = ctk.CTkFrame(self.write_email_frame, width=410, height=133)
        self.body_frame.place(relx=0.022, rely=0.193)

        self.body_label = ctk.CTkLabel(self.body_frame, text="LAIŠKAS:", width=54, height=21)
        self.body_label.place(relx=0.024, rely=0.444)

        self.body_textbox = ctk.CTkTextbox(self.body_frame, wrap="word", width=300, height=110)
        self.body_textbox.place(relx=0.165, rely=0.074)

        # Subject frame within write_email_frame
        self.subject_frame = ctk.CTkFrame(self.write_email_frame, width=410, height=60)
        self.subject_frame.place(relx=0.022, rely=0.024)

        self.subject_label = ctk.CTkLabel(self.subject_frame, text="TEMA:", width=44, height=21)
        self.subject_label.place(relx=0.047, rely=0.313)

        self.subject_entry = ctk.CTkEntry(self.subject_frame, width=300, height=20)
        self.subject_entry.place(relx=0.164, rely=0.313)

        # Sending email frame
        self.send_email_frame = ctk.CTkFrame(self.write_email_frame, width=410, height=183)
        self.send_email_frame.place(relx=0.022, rely=0.53)

        self.user_selection_listbox = ctk.CTkTextbox(self.send_email_frame, selectmode=tk.MULTIPLE, width=25, height=10)
        self.user_selection_listbox.place(relx=0.505, rely=0.162, relheight=0.768, relwidth=0.456)
        

        self.user_selection_label = ctk.CTkLabel(self.send_email_frame, text="PASIRINKITE KAM SIŲSTI:", width=144, height=21)
        self.user_selection_label.place(relx=0.5, rely=0.05)

        checkbox_people_var = tk.BooleanVar()
        self.checkbox_people = ctk.CTkCheckBox(self.send_email_frame, text="PAŽYMĖTI VISUS ŽMONES", variable=checkbox_people_var, 
                                            command=lambda: toggle_selection_checkbox_people(self.user_selection_listbox, checkbox_people_var, self.send_email_progressbar_label), font=("Roboto", 10))
        self.checkbox_people.place(relx=0.024, rely=0.216, relheight=0.135, relwidth=0.402)

        self.send_email_progressbar = ttk.Progressbar(self.send_email_frame, orient="horizontal", length=175, mode="determinate")
        self.send_email_progressbar.place(relx=0.05, rely=0.595)

        self.send_email_progressbar_label = ctk.CTkLabel(self.send_email_frame, text=f"išsiųsta:0/{len(Import.users)}", width=83, height=17)
        self.send_email_progressbar_label.place(relx=0.130, rely=0.757)

        self.user_selection_listbox.bind("<<ListboxSelect>>",
                                lambda e: update_selection_count(self.user_selection_listbox, self.send_email_progressbar_label))

        self.send_email_btn = ctk.CTkButton(self.send_email_frame, text="SIŲSTI", command=lambda:send_email_btn_pressed(self.subject_entry, self.body_textbox, self.user_selection_listbox, self.send_email_progressbar, self.send_email_progressbar_label, Import.users, Controller_login_frame.login_gmail, Controller_login_frame.login_password, self.user_choice_option_menu), width=77, height=26)
        self.send_email_btn.place(relx=0.100, rely=0.378)

# Login frame
        self.login_frame = ctk.CTkFrame(self.main_frame_content, width=407, height=213)

        self.login_label = ctk.CTkLabel(self.login_frame, text="PRISIJUNGIMAS", width=144, height=21, font=("Roboto", 24))
        self.login_label.place(relx=0.305, rely=0.093)

        self.gmail_entry = ctk.CTkEntry(self.login_frame, width=300, height=20, placeholder_text="Elektroninis paštas")
        self.gmail_entry.place(relx=0.150, rely=0.279)

        self.password_entry = ctk.CTkEntry(self.login_frame, width=200, height=20, show="*", placeholder_text="Slaptažodis")
        self.password_entry.place(relx=0.265, rely=0.465)

        show_password_var = tk.BooleanVar()
        self.show_password_checkbox = ctk.CTkCheckBox(self.login_frame, text="Rodyti slaptažodį", variable=show_password_var,
                                                      command=lambda:Controller_login_frame.toggle_selection_checkbox_password(show_password_var, self.password_entry))
        self.show_password_checkbox.place(relx=0.63, rely=0.651)

        self.login_btn = ctk.CTkButton(self.login_frame, text="PRISIJUNGTI", command=lambda:Controller_login_frame.login_user(self.password_entry, self.gmail_entry, self.username_label), width=85, height=26)
        self.login_btn.place(relx=0.390, rely=0.651)



#help frame
        self.help_frame= ctk.CTkFrame(self.main_frame_content, width=457, height=400)

        self.excel_example_label = ctk.CTkLabel(self.help_frame, text="SUKURTI EXCEL FAILO TRAFARETĄ:", width=141, height=21)
        self.excel_example_label.place(relx=0.024, rely=0.1)

        self.excel_example_entry = ctk.CTkEntry(self.help_frame, placeholder_text="failo vardas", width=141, height=21)
        self.excel_example_entry.place(relx=0.024, rely=0.2)

        self.xlsx_label = ctk.CTkLabel(self.help_frame, text=".xlsx")
        self.xlsx_label.place(relx=0.34, rely=0.2)

        self.excel_example_btn = ctk.CTkButton(self.help_frame, text="KURTI", command=lambda: generate_excel_example(self.excel_example_entry.get(), self.user_choice_option_menu), width=87, height=26)
        self.excel_example_btn.place(relx=0.110, rely=0.3)

        self.password_create_label = ctk.CTkLabel(
                self.help_frame,
                text="SLAPTAŽODŽIO KŪRIMAS:\n"
                        "1. Įjungti 2 faktorių autentifikaciją savo Gmail paskyroje\n"
                        "2. Eiti į:",
                anchor="w",
                justify="left"
                )
        self.password_create_label.place(relx=0.024, rely=0.4)

        # Clickable link label
        link_label = ctk.CTkLabel(
        self.help_frame,
        text="https://support.google.com/accounts/answer/185833?hl=en",
        text_color = "light blue",
        cursor="hand2"
        )
        link_label.place(relx=0.03, rely=0.52)  # Adjust position to align with the text
        link_label.bind("<Button-1>", lambda event:Common.open_link("https://support.google.com/accounts/answer/185833?hl=en"))

        # Remaining instructions
        self.remaining_text = ctk.CTkLabel(
        self.help_frame,
        text="nusileisti žemyn ir paspausti: press Create and manage your app passwords\n"
                "3. Prisijungti į norimą Gmail paskyrą\n"
                "4. Sugeneruoti slaptažodį, kur nors išsaugoti jį ir įrašyti, kai naudositės\n"
                "   programėle PRISIJUNGIMAS skiltyje",
        anchor="w",
        justify="left"
        )
        self.remaining_text.place(relx=0.024, rely=0.6)

        self.help_label = ctk.CTkLabel(self.help_frame, text="Jeigu kyla klausimų, kreipkitės į:\nbdanielius2003@gmail.com", width=141, height=21)
        self.help_label.place(relx=0.024, rely=0.8)