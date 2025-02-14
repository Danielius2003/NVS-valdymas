import sys
import webbrowser

def safe_print(text):
    print(text.encode(sys.stdout.encoding, errors='replace').decode(sys.stdout.encoding))

def is_valid(user):
    """Checks if all attributes are not None"""
    return all(value is not None for value in vars(user).values())

def open_link(event):
    webbrowser.open("https://support.google.com/accounts/answer/185833?hl=en")
