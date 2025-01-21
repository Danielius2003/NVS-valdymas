import sys

def safe_print(text):
    print(text.encode(sys.stdout.encoding, errors='replace').decode(sys.stdout.encoding))