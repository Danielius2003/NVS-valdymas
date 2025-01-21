import tkinter as tk
from App_structure import NVS_valdymas

def main():
    root = tk.Tk()
    app = NVS_valdymas(root)
    root.mainloop()

if __name__ == "__main__":
    main()