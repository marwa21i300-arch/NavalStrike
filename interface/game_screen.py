import tkinter as tk
from tkinter import messagebox
import random

from game.board import Board

NAVY = "#071A2F"
PANEL = "#102B46"
SEA = "#0B3555"
CYAN = "#35C6D9"
WHITE = "#F4F8FB"
RED = "#EF6262"
GRAY = "#A9B8C5"
GOLD = "#FFC857"


def show_game_screen(window, player, player_board):

    for widget in window.winfo_children():
        widget.destroy()

    computer_board = Board()
    computer_board.place_computer_ships()

    player_attacked = set()
    computer_attacked = set()
    game_over = False

    main = tk.Frame(window, bg=NAVY)
    main.pack(expand=True, fill="both")

    tk.Label(
        main,
        text="⚓ NAVAL STRIKE - BATTLE",
        font=("Arial", 25, "bold"),
        bg=NAVY,
        fg=WHITE
    ).pack(pady=15)

    status = tk.Label(
        main,
        text=f"{player}, select an enemy location!",
        font=("Arial", 13, "bold"),
        bg=NAVY,
        fg=CYAN
    )
    status.pack(pady=10)

    boards = tk.Frame(main, bg=NAVY)
    boards.pack(pady=15)

    player_frame = tk.LabelFrame(
        boards,
        text=f"{player.upper()} - YOUR FLEET",
        font=("Arial", 12, "bold"),
        bg=PANEL,
        fg=WHITE,
        padx=10,
        pady=10
    )
    player_frame.pack(side="left", padx=15)

    enemy_frame = tk.LabelFrame(
        boards,
        text="ENEMY FLEET",
        font=("Arial", 12, "bold"),
        bg=PANEL,
        fg=WHITE,
        padx=10,
        pady=10
    )
    enemy_frame.pack(side="left", padx=15)

    player_buttons = []
    enemy_buttons = []

    # Player board

    for row in range(10):
        button_row = []

        for col in range(10):

            cell = player_board.grid[row][col]

            button = tk.Button(
                player_frame,
                text="S" if cell is not None else "",
                width=3,
                height=1,
                bg="#4FA3D1" if cell is not None else SEA,
                fg=WHITE,
                disabledforeground=WHITE,
                state="disabled",
                relief="flat"
            )

            button.grid(row=row, column=col, padx=2, pady=2)
            button_row.append(button)

        player_buttons.append(button_row)

    # Enemy board

    def disable_enemy_board():
        for row in enemy_buttons:
            for button in row:
                button.config(state="disabled")

    def finish_game(winner):

        nonlocal game_over
        game_over = True
        disable_enemy_board()

        if winner == "player":
            status.config(text="VICTORY! ENEMY FLEET DESTROYED")
            messagebox.showinfo(
                "VICTORY",
                f"Congratulations, {player}! You won!"
            )
        else:
            status.config(text="DEFEAT! YOUR FLEET WAS DESTROYED")
            messagebox.showinfo(
                "GAME OVER",
                "The computer has won the battle."
            )

    def computer_attack():

        nonlocal game_over

        if game_over:
            return

        available = [
            (r, c)
            for r in range(10)
            for c in range(10)
            if (r, c) not in computer_attacked
        ]

        if not available:
            return

        row, col = random.choice(available)
        computer_attacked.add((row, col))

        target = player_board.grid[row][col]

        if target is not None:

            target.hits.append((row, col))

            player_buttons[row][col].config(
                text="X",
                bg=RED,
                fg=WHITE
            )

            status.config(text="ENEMY HIT! YOUR SHIP IS DAMAGED")

        else:

            player_buttons[row][col].config(
                text="O",
                bg=GRAY,
                fg=NAVY
            )

            status.config(text="ENEMY MISSED!")

        if all(ship.is_sunk() for ship in player_board.ships):
            finish_game("computer")

    def attack(row, col):

        nonlocal game_over

        if game_over or (row, col) in player_attacked:
            return

        player_attacked.add((row, col))

        target = computer_board.grid[row][col]

        if target is not None:

            target.hits.append((row, col))

            enemy_buttons[row][col].config(
                text="X",
                bg=RED,
                fg=WHITE,
                state="disabled"
            )

            status.config(text="DIRECT HIT! ENEMY SHIP DAMAGED")

        else:

            enemy_buttons[row][col].config(
                text="O",
                bg=GRAY,
                fg=NAVY,
                state="disabled"
            )

            status.config(text="MISS! ENEMY SHIP NOT FOUND")

        if all(ship.is_sunk() for ship in computer_board.ships):
            finish_game("player")
            return

        window.after(700, computer_attack)

    for row in range(10):
        button_row = []

        for col in range(10):

            button = tk.Button(
                enemy_frame,
                text="",
                width=3,
                height=1,
                bg=SEA,
                fg=WHITE,
                activebackground=CYAN,
                relief="flat",
                cursor="hand2",
                command=lambda r=row, c=col: attack(r, c)
            )

            button.grid(row=row, column=col, padx=2, pady=2)
            button_row.append(button)

        enemy_buttons.append(button_row)

    # Legend

    legend = tk.Frame(main, bg=NAVY)
    legend.pack(pady=15)

    tk.Label(
        legend,
        text="S = SHIP",
        bg=NAVY,
        fg="#4FA3D1",
        font=("Arial", 10, "bold")
    ).pack(side="left", padx=12)

    tk.Label(
        legend,
        text="X = HIT",
        bg=NAVY,
        fg=RED,
        font=("Arial", 10, "bold")
    ).pack(side="left", padx=12)

    tk.Label(
        legend,
        text="O = MISS",
        bg=NAVY,
        fg=GRAY,
        font=("Arial", 10, "bold")
    ).pack(side="left", padx=12)