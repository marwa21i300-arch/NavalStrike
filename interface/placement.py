
import tkinter as tk
from tkinter import messagebox

from game.board import Board
from interface.game_screen import show_game_screen


def show_placement(window, player):

    for widget in window.winfo_children():
        widget.destroy()

    # Automatically place all five ships
    player_board = Board()
    player_board.place_computer_ships()

    selected_ship = None
    pending_click = None
    buttons = []

    heading = tk.Label(
        window,
        text="SHIP PLACEMENT",
        font=("Arial", 22, "bold")
    )
    heading.pack(pady=8)

    tk.Label(
        window,
        text=f"{player}, your ships have been placed automatically!",
        font=("Arial", 11)
    ).pack(pady=4)

    status = tk.Label(
        window,
        text="Select a ship to move it. Double-click to rotate.",
        font=("Arial", 10, "bold")
    )
    status.pack(pady=5)

    board_frame = tk.Frame(window)
    board_frame.pack(pady=10)

    def refresh_board():

        for row in range(10):
            for col in range(10):

                ship = player_board.grid[row][col]
                button = buttons[row][col]

                if ship is not None:

                    button.config(
                        text="S",
                        bg="gold" if ship == selected_ship else "lightblue",
                        fg="black"
                    )

                else:

                    button.config(
                        text="",
                        bg="white",
                        fg="black"
                    )

    def remove_ship(ship):

        for row, col in ship.positions:
            player_board.grid[row][col] = None

        player_board.ships.remove(ship)
        ship.positions = []

    def restore_ship(ship, positions, direction):

        ship.positions = []

        for row, col in positions:
            player_board.grid[row][col] = ship
            ship.positions.append((row, col))

        ship.direction = direction

        if ship not in player_board.ships:
            player_board.ships.append(ship)

    def move_ship(row, col):

        nonlocal selected_ship

        if selected_ship is None:
            return

        if player_board.grid[row][col] is not None:
            status.config(text="Choose an empty position to move the ship.")
            return

        old_positions = selected_ship.positions[:]
        old_direction = selected_ship.direction

        remove_ship(selected_ship)

        success = player_board.place_ship(
            selected_ship,
            row,
            col,
            old_direction
        )

        if not success:

            restore_ship(
                selected_ship,
                old_positions,
                old_direction
            )

            status.config(
                text="Invalid position! The ship cannot overlap or leave the board."
            )

            refresh_board()
            return

        status.config(text=f"{selected_ship.name} moved successfully.")

        selected_ship = None
        refresh_board()

    def rotate_ship(ship):

        nonlocal selected_ship

        old_positions = ship.positions[:]
        old_direction = ship.direction

        anchor_row = min(r for r, c in old_positions)
        anchor_col = min(c for r, c in old_positions)

        new_direction = (
            "Vertical"
            if old_direction == "Horizontal"
            else "Horizontal"
        )

        remove_ship(ship)

        success = player_board.place_ship(
            ship,
            anchor_row,
            anchor_col,
            new_direction
        )

        if not success:

            restore_ship(
                ship,
                old_positions,
                old_direction
            )

            status.config(
                text="Cannot rotate here. There is not enough space."
            )

        else:

            status.config(
                text=f"{ship.name} rotated to {new_direction}."
            )

        selected_ship = ship
        refresh_board()

    def process_single_click(row, col):

        nonlocal selected_ship

        ship = player_board.grid[row][col]

        if selected_ship is None:

            if ship is not None:
                selected_ship = ship
                status.config(
                    text=f"{ship.name} selected. Click an empty position to move it."
                )

        else:

            if ship == selected_ship:
                selected_ship = None
                status.config(text="Selection cancelled.")

            elif ship is not None:
                selected_ship = ship
                status.config(
                    text=f"{ship.name} selected. Click an empty position to move it."
                )

            else:
                move_ship(row, col)

        refresh_board()

    def handle_click(row, col):

        nonlocal pending_click

        if pending_click is not None:
            window.after_cancel(pending_click)

        pending_click = window.after(
            250,
            lambda: process_single_click(row, col)
        )

    def handle_double_click(row, col):

        nonlocal pending_click, selected_ship

        if pending_click is not None:
            window.after_cancel(pending_click)
            pending_click = None

        ship = player_board.grid[row][col]

        if ship is None:
            status.config(text="Double-click directly on a ship to rotate it.")
            return

        selected_ship = ship
        rotate_ship(ship)

    for row in range(10):

        button_row = []

        for col in range(10):

            button = tk.Button(
                board_frame,
                text="",
                width=3,
                height=1
            )

            button.grid(
                row=row,
                column=col,
                padx=2,
                pady=2
            )

            button.bind(
                "<Button-1>",
                lambda event, r=row, c=col: handle_click(r, c)
            )

            button.bind(
                "<Double-Button-1>",
                lambda event, r=row, c=col: handle_double_click(r, c)
            )

            button_row.append(button)

        buttons.append(button_row)

    refresh_board()

    instructions = tk.Label(
        window,
        text="Click ship → Select | Click empty cell → Move | Double-click ship → Rotate",
        font=("Arial", 9)
    )
    instructions.pack(pady=5)

    def confirm_placement():

        if len(player_board.ships) != 5:
            messagebox.showerror(
                "Placement Error",
                "All five ships must be placed."
            )
            return

        show_game_screen(
            window,
            player,
            player_board
        )

    confirm_button = tk.Button(
        window,
        text="CONFIRM PLACEMENT",
        width=22,
        command=confirm_placement
    )
    confirm_button.pack(pady=10)
