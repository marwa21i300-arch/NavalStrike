import tkinter as tk
from tkinter import messagebox
from interface.placement import show_placement

NAVY = "#071A2F"
PANEL = "#102B46"
CYAN = "#35C6D9"
WHITE = "#F4F8FB"
MUTED = "#A9BFD0"


def show_player_setup(window):

    for widget in window.winfo_children():
        widget.destroy()

    frame = tk.Frame(window, bg=NAVY)
    frame.pack(expand=True)

    tk.Label(
        frame,
        text="PLAYER SETUP",
        font=("Arial", 28, "bold"),
        bg=NAVY,
        fg=WHITE
    ).pack(pady=30)

    tk.Label(
        frame,
        text="Enter your commander name",
        font=("Arial", 13),
        bg=NAVY,
        fg=MUTED
    ).pack(pady=10)

    name_entry = tk.Entry(
        frame,
        font=("Arial", 16),
        width=25,
        justify="center",
        bg=PANEL,
        fg=WHITE,
        insertbackground=WHITE,
        relief="flat"
    )
    name_entry.pack(ipady=12, pady=15)
    name_entry.focus()

    def continue_game():

        player = name_entry.get().strip()

        if not player:
            messagebox.showwarning(
                "Missing Name",
                "Please enter your commander name."
            )
            return

        show_placement(window, player)

    tk.Button(
        frame,
        text="CONTINUE",
        font=("Arial", 12, "bold"),
        bg=CYAN,
        fg=NAVY,
        width=22,
        height=2,
        relief="flat",
        command=continue_game
    ).pack(pady=20)

    tk.Button(
        frame,
        text="BACK",
        font=("Arial", 11),
        bg=PANEL,
        fg=WHITE,
        width=22,
        relief="flat",
        command=lambda: return_home(window)
    ).pack()


def return_home(window):
    from interface.menu import create_menu
    create_menu(window)