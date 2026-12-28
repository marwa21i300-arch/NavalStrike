import tkinter as tk
from tkinter import messagebox
from interface.player_setup import show_player_setup

NAVY = "#071A2F"
PANEL = "#102B46"
CYAN = "#35C6D9"
WHITE = "#F4F8FB"
MUTED = "#A9BFD0"
GOLD = "#FFC857"


def clear_screen(window):
    for widget in window.winfo_children():
        widget.destroy()


def create_menu(window):
    clear_screen(window)

    container = tk.Frame(window, bg=NAVY)
    container.pack(expand=True, fill="both")

    tk.Label(
        container,
        text="⚓",
        font=("Arial", 55),
        bg=NAVY,
        fg=CYAN
    ).pack(pady=(70, 10))

    tk.Label(
        container,
        text="NAVAL STRIKE",
        font=("Arial", 36, "bold"),
        bg=NAVY,
        fg=WHITE
    ).pack()

    tk.Label(
        container,
        text="COMMAND THE OCEAN. WIN THE BATTLE.",
        font=("Arial", 11, "bold"),
        bg=NAVY,
        fg=CYAN
    ).pack(pady=12)

    tk.Frame(
        container,
        bg=CYAN,
        height=2,
        width=350
    ).pack(pady=20)

    tk.Button(
        container,
        text="START GAME",
        font=("Arial", 13, "bold"),
        bg=CYAN,
        fg=NAVY,
        width=24,
        height=2,
        relief="flat",
        cursor="hand2",
        command=lambda: show_player_setup(window)
    ).pack(pady=12)

    tk.Button(
        container,
        text="HOW TO PLAY",
        font=("Arial", 12, "bold"),
        bg=PANEL,
        fg=WHITE,
        width=24,
        height=2,
        relief="flat",
        cursor="hand2",
        command=lambda: messagebox.showinfo(
            "How to Play",
            "1. Enter your player name.\n"
            "2. Place all five ships.\n"
            "3. Attack the enemy grid.\n"
            "4. Destroy all enemy ships to win!"
        )
    ).pack(pady=8)

    tk.Button(
        container,
        text="EXIT",
        font=("Arial", 12, "bold"),
        bg="#8B2635",
        fg=WHITE,
        width=24,
        height=2,
        relief="flat",
        cursor="hand2",
        command=window.destroy
    ).pack(pady=8)

    tk.Label(
        container,
        text="FINAL YEAR PROJECT | PYTHON + TKINTER",
        font=("Arial", 9),
        bg=NAVY,
        fg=MUTED
    ).pack(side="bottom", pady=25)