
import tkinter as tk
from tkinter import messagebox
import random

from game.board import Board


def show_game_screen(window, player, player_board):

    for widget in window.winfo_children():
        widget.destroy()

    computer_board = Board()
    computer_board.place_computer_ships()

    player_attacked = set()
    computer_attacked = set()

    game_over = False
    player_turn = True

    heading = tk.Label(
        window,
        text="NAVAL STRIKE - BATTLE",
        font=("Arial", 22, "bold")
    )
    heading.pack(pady=10)

    status = tk.Label(
        window,
        text=f"{player}'s turn — choose a target!",
        font=("Arial", 12, "bold")
    )
    status.pack(pady=5)

    boards_frame = tk.Frame(window)
    boards_frame.pack(pady=15)

    player_frame = tk.LabelFrame(
        boards_frame,
        text=f"{player}'s Board",
        padx=8,
        pady=8
    )
    player_frame.pack(side="left", padx=10)

    computer_frame = tk.LabelFrame(
        boards_frame,
        text="Computer's Board",
        padx=8,
        pady=8
    )
    computer_frame.pack(side="left", padx=10)

    player_buttons = []
    computer_buttons = []

    def disable_computer_board():

        for row in computer_buttons:
            for button in row:
                button.config(state="disabled")

    def enable_computer_board():

        for r in range(10):
            for c in range(10):

                if (r, c) not in player_attacked:
                    computer_buttons[r][c].config(state="normal")

    def check_winner(board):
        return all(ship.is_sunk() for ship in board.ships)

    # Display player's board

    for row in range(10):

        button_row = []

        for col in range(10):

            cell = player_board.grid[row][col]

            button = tk.Button(
                player_frame,
                text="S" if cell is not None else " ",
                width=2,
                height=1,
                state="disabled",
                disabledforeground="black",
                bg="lightblue" if cell is not None else "white"
            )

            button.grid(row=row, column=col, padx=1, pady=1)
            button_row.append(button)

        player_buttons.append(button_row)

    # Computer attack

    def computer_attack():

        nonlocal game_over, player_turn

        if game_over:
            return

        available_cells = [
            (r, c)
            for r in range(10)
            for c in range(10)
            if (r, c) not in computer_attacked
        ]

        if not available_cells:
            return

        row, col = random.choice(available_cells)
        computer_attacked.add((row, col))

        target = player_board.grid[row][col]

        if target is not None:

            target.hits.append((row, col))

            player_buttons[row][col].config(
                text="X",
                bg="lightcoral",
                disabledforeground="black"
            )

            status.config(text=f"Computer hit your {target.name}!")

        else:

            player_buttons[row][col].config(
                text="O",
                bg="lightgray",
                disabledforeground="black"
            )

            status.config(text="Computer missed!")

        if check_winner(player_board):

            game_over = True
            status.config(text="Computer wins!")

            disable_computer_board()

            messagebox.showinfo(
                "Game Over",
                "The computer destroyed all your ships!"
            )

            return

        player_turn = True
        enable_computer_board()

        status.config(
            text=f"{player}'s turn — choose a target!"
        )

    # Player attack

    def attack(row, col):

        nonlocal game_over, player_turn

        if game_over or not player_turn:
            return

        if (row, col) in player_attacked:
            return

        player_turn = False
        player_attacked.add((row, col))

        disable_computer_board()

        target = computer_board.grid[row][col]

        if target is not None:

            target.hits.append((row, col))

            computer_buttons[row][col].config(
                text="X",
                bg="lightcoral",
                disabledforeground="black",
                state="disabled"
            )

            status.config(text="You hit a computer ship!")

        else:

            computer_buttons[row][col].config(
                text="O",
                bg="lightgray",
                disabledforeground="black",
                state="disabled"
            )

            status.config(text="You missed!")

        if check_winner(computer_board):

            game_over = True
            status.config(text="You win!")

            messagebox.showinfo(
                "Game Over",
                f"Congratulations, {player}! You defeated the computer."
            )

            return

        status.config(text="Computer's turn...")

        window.after(700, computer_attack)

    # Display computer's hidden board

    for row in range(10):

        button_row = []

        for col in range(10):

            button = tk.Button(
                computer_frame,
                text=" ",
                width=2,
                height=1,
                command=lambda r=row, c=col: attack(r, c)
            )

            button.grid(row=row, column=col, padx=1, pady=1)
            button_row.append(button)

        computer_buttons.append(button_row)

    legend = tk.Label(
        window,
        text="S = Your ship     X = Hit     O = Miss",
        font=("Arial", 10)
    )
    legend.pack(pady=10)
