import tkinter as tk
from App_structure import NVS_valdymas
import sys

sys.setrecursionlimit(sys.getrecursionlimit() * 5)


def main():
    root = tk.Tk()
    app = NVS_valdymas(root)
    root.mainloop()

if __name__ == "__main__":
    main()