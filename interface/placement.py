
import tkinter as tk


def show_placement(window, player):

    for widget in window.winfo_children():
        widget.destroy()

    tk.Label(
        window,
        text="SHIP PLACEMENT",
        font=("Arial", 24, "bold")
    ).pack(pady=30)

    tk.Label(
        window,
        text=f"Welcome, {player}!",
        font=("Arial", 14)
    ).pack(pady=10)

    tk.Label(
        window,
        text="Your opponent is the Computer.",
        font=("Arial", 12)
    ).pack(pady=10)

    tk.Label(
        window,
        text="Prepare to place your five ships!",
        font=("Arial", 12, "bold")
    ).pack(pady=20)
