from Contollers import Contoller_write_email_frame
import Import

def show_write_email_frame(import_frame, login_frame, write_email_frame, user_selection_listbox):
    import_frame.place_forget()
    login_frame.place_forget()
    write_email_frame.place(relx=0.0, rely=0.0)
    Contoller_write_email_frame.update_user_listbox(user_selection_listbox, Import.users)

def show_login_frame(import_frame, login_frame, write_email_frame):
    import_frame.place_forget()
    write_email_frame.place_forget()
    login_frame.place(relx=0.043, rely=0.192)

def show_import_frame(import_frame, login_frame, write_email_frame):
    login_frame.place_forget()
    write_email_frame.place_forget()
    import_frame.place(relx=0.0, rely=0.0)