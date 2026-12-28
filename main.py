import tkinter as tk
from interface.menu import create_menu

root = tk.Tk()
root.title("NAVAL STRIKE")
root.geometry("1120x780")
root.minsize(980, 700)
root.configure(bg="#071A2F")

create_menu(root)

root.mainloop()