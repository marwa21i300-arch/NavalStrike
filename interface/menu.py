
import tkinter as tk
from tkinter import messagebox
from interface.player_setup import show_player_setup


def create_menu(window):

    heading = tk.Label(
        window,
        text="NAVAL STRIKE",
        font=("Arial", 26, "bold")
    )
    heading.pack(pady=40)

    start_button = tk.Button(
        window,
        text="START GAME",
        width=20,
        command=lambda: show_player_setup(window)
    )
    start_button.pack(pady=10)

    instructions_button = tk.Button(
        window,
        text="INSTRUCTIONS",
        width=20,
        command=lambda: messagebox.showinfo(
            "Instructions",
            "Defeat your opponent by destroying all their ships!"
        )
    )
    instructions_button.pack(pady=10)

    exit_button = tk.Button(
        window,
        text="EXIT",
        width=20,
        command=window.destroy
    )
    exit_button.pack(pady=10)
