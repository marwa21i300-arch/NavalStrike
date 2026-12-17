
import tkinter as tk
from tkinter import messagebox
from interface.player_setup import show_player_setup

# Theme colours
BG = "#071A2F"
CARD = "#102B46"
CYAN = "#35C6D9"
WHITE = "#F4F8FB"
MUTED = "#A9BFD0"


def create_menu(window):

    # Clear previous screen
    for widget in window.winfo_children():
        widget.destroy()

    window.configure(bg=BG)
    window.title("NAVAL STRIKE")

    # Main heading
    tk.Label(
        window,
        text="⚓ NAVAL STRIKE",
        font=("Arial", 30, "bold"),
        fg=CYAN,
        bg=BG
    ).pack(pady=(65, 10))

    tk.Label(
        window,
        text="COMMAND THE OCEAN",
        font=("Arial", 12, "bold"),
        fg=WHITE,
        bg=BG
    ).pack()

    tk.Label(
        window,
        text="Plan your strategy. Deploy your fleet. Win the battle.",
        font=("Arial", 11),
        fg=MUTED,
        bg=BG
    ).pack(pady=12)

    # Main card
    card = tk.Frame(
        window,
        bg=CARD,
        padx=55,
        pady=35
    )
    card.pack(pady=30)

    tk.Label(
        card,
        text="READY, CAPTAIN?",
        font=("Arial", 19, "bold"),
        fg=WHITE,
        bg=CARD
    ).pack(pady=(0, 20))

    # Start button
    start_button = tk.Button(
        card,
        text="START GAME",
        font=("Arial", 12, "bold"),
        width=23,
        height=2,
        bg=CYAN,
        fg=BG,
        activebackground="#20AABD",
        relief="flat",
        cursor="hand2",
        command=lambda: show_player_setup(window)
    )
    start_button.pack(pady=10)

    # Instructions
    instructions_button = tk.Button(
        card,
        text="HOW TO PLAY",
        font=("Arial", 11, "bold"),
        width=23,
        height=2,
        bg="#244866",
        fg=WHITE,
        activebackground="#315D7C",
        relief="flat",
        cursor="hand2",
        command=lambda: show_instructions(window)
    )
    instructions_button.pack(pady=10)

    # Exit
    exit_button = tk.Button(
        card,
        text="EXIT",
        font=("Arial", 11, "bold"),
        width=23,
        height=2,
        bg="#8D3945",
        fg=WHITE,
        activebackground="#A84955",
        relief="flat",
        cursor="hand2",
        command=window.destroy
    )
    exit_button.pack(pady=10)

    tk.Label(
        window,
        text="BATTLESHIP STRATEGY GAME",
        font=("Arial", 9),
        fg=MUTED,
        bg=BG
    ).pack(side="bottom", pady=20)


def show_instructions(window):

    messagebox.showinfo(
        "How to Play",
        "NAVAL STRIKE - GAME INSTRUCTIONS\n\n"
        "1. Enter your player name.\n"
        "2. Place five ships on your board.\n"
        "3. Select horizontal or vertical direction.\n"
        "4. Start the battle.\n"
        "5. Attack the computer's board.\n"
        "6. Sink all enemy ships to win!\n\n"
        "X = Hit\n"
        "O = Miss\n"
        "S = Ship"
    )
