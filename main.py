
import tkinter as tk
from interface.menu import create_menu

window = tk.Tk()

window.title("Naval Strike")
window.geometry("850x750")
window.resizable(False, False)

create_menu(window)

window.mainloop()
