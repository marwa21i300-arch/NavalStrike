
import tkinter as tk
from tkinter import messagebox
from interface.placement import show_placement


def show_player_setup(window):

    for widget in window.winfo_children():
        widget.destroy()

    heading = tk.Label(
        window,
        text="PLAYER SETUP",
        font=("Arial", 24, "bold")
    )
    heading.pack(pady=30)

    tk.Label(
        window,
        text="Enter Your Name"
    ).pack()

    player_entry = tk.Entry(window, width=25)
    player_entry.pack(pady=10)

    tk.Label(
        window,
        text="Opponent: Computer",
        font=("Arial", 12, "bold")
    ).pack(pady=15)

    def continue_game():

        player = player_entry.get().strip()

        if not player:
            messagebox.showwarning(
                "Missing Name",
                "Please enter your name."
            )
            return

        show_placement(window, player)

    tk.Button(
        window,
        text="CONTINUE",
        width=20,
        command=continue_game
    ).pack(pady=20)
 