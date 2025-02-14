import customtkinter as ctk
from Contollers import Contoller_write_email_frame
import Import


active_button = None

default_button_colors = {}  # Dictionary to store original button colors

def set_active_button(button, all_buttons):
    """Updates the active button style and resets others."""
    global active_button

    # Store original colors if not already stored
    if not default_button_colors:
        for btn in all_buttons:
            default_button_colors[btn] = btn._fg_color  # Store default color

    # Reset all buttons to their original color
    for btn in all_buttons:
        btn.configure(fg_color=default_button_colors[btn])

    # Highlight the active button
    button.configure(fg_color="gray")  
    active_button = button 

def show_write_email_frame(import_frame, login_frame, write_email_frame, help_frame, user_selection_listbox, button, all_buttons):
    import_frame.place_forget()
    login_frame.place_forget()
    help_frame.place_forget()
    write_email_frame.place(relx=0.0, rely=0.0)
    Contoller_write_email_frame.update_user_listbox(user_selection_listbox, Import.users)

    set_active_button(button, all_buttons)

def show_login_frame(import_frame, login_frame, write_email_frame, help_frame, button, all_buttons):
    import_frame.place_forget()
    write_email_frame.place_forget()
    help_frame.place_forget()
    login_frame.place(relx=0.02, rely=0.192)

    set_active_button(button, all_buttons)

def show_import_frame(import_frame, login_frame, write_email_frame, help_frame, button, all_buttons):
    login_frame.place_forget()
    write_email_frame.place_forget()
    help_frame.place_forget()
    import_frame.place(relx=0.022, rely=0.096)

    set_active_button(button, all_buttons)

def show_help_frame(import_frame, login_frame, write_email_frame, help_frame, button, all_buttons):
    login_frame.place_forget()
    write_email_frame.place_forget()
    import_frame.place_forget()
    help_frame.place(relx=0.022, rely=0.0)

    set_active_button(button, all_buttons)

def night_mode_pressed(night_mode_var):
    if night_mode_var.get() == 1:
        ctk.set_appearance_mode("Dark") 
        print("Dark mode enabled")
    else:
        ctk.set_appearance_mode("Light")
        print("Dark mode disabled")
