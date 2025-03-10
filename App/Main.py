import customtkinter as ctk
from App_structure import NVS_valdymas
import sys

sys.setrecursionlimit(sys.getrecursionlimit() * 5)


def main():
    root = ctk.CTk()
    app = NVS_valdymas(root)
    root.mainloop()

if __name__ == "__main__":
    main()