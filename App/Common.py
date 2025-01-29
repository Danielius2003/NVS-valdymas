import sys

def safe_print(text):
    print(text.encode(sys.stdout.encoding, errors='replace').decode(sys.stdout.encoding))

def is_valid(user):
        """Checks if all attributes are not None"""
        return all(value is not None for value in vars.values())