
import tkinter as tk
from tkinter import messagebox

from game.board import Board
from game.ship import Ship
from interface.game_screen import show_game_screen


def show_placement(window, player):

    for widget in window.winfo_children():
        widget.destroy()

    ships = [
        ("Carrier", 5),
        ("Battleship", 4),
        ("Cruiser", 3),
        ("Submarine", 3),
        ("Destroyer", 2)
    ]

    player_board = Board()
    buttons = []
    current_ship = 0

    direction = tk.StringVar(value="Horizontal")

    heading = tk.Label(
        window,
        text="SHIP PLACEMENT",
        font=("Arial", 22, "bold")
    )
    heading.pack(pady=10)

    tk.Label(
        window,
        text=f"{player}, place your ships!",
        font=("Arial", 12)
    ).pack(pady=5)

    status = tk.Label(
        window,
        text="",
        font=("Arial", 11, "bold")
    )
    status.pack(pady=5)

    direction_frame = tk.Frame(window)
    direction_frame.pack(pady=5)

    tk.Label(
        direction_frame,
        text="Direction:"
    ).pack(side="left", padx=5)

    tk.Radiobutton(
        direction_frame,
        text="Horizontal",
        variable=direction,
        value="Horizontal"
    ).pack(side="left")

    tk.Radiobutton(
        direction_frame,
        text="Vertical",
        variable=direction,
        value="Vertical"
    ).pack(side="left")

    board_frame = tk.Frame(window)
    board_frame.pack(pady=10)

    start_button = tk.Button(
        window,
        text="START BATTLE",
        width=20,
        state="disabled",
        command=lambda: show_game_screen(
            window, player, player_board
        )
    )
    start_button.pack(pady=10)

    def update_status():

        if current_ship < len(ships):
            name, size = ships[current_ship]
            status.config(text=f"Place {name} ({size} cells)")

        else:
            status.config(text="All five ships placed!")
            start_button.config(state="normal")

    def place_ship(row, col):

        nonlocal current_ship

        if current_ship >= len(ships):
            return

        name, size = ships[current_ship]

        ship = Ship(name, size)

        success = player_board.place_ship(
            ship,
            row,
            col,
            direction.get()
        )

        if not success:
            messagebox.showwarning(
                "Invalid Placement",
                "The ship cannot be placed there. "
                "Check the board boundaries and overlaps."
            )
            return

        for r, c in ship.positions:
            buttons[r][c].config(
                text="S",
                bg="lightblue",
                state="disabled"
            )

        current_ship += 1
        update_status()

        if current_ship == len(ships):
            messagebox.showinfo(
                "Placement Complete",
                "All five ships have been placed!"
            )

    for row in range(10):

        button_row = []

        for col in range(10):

            button = tk.Button(
                board_frame,
                text=" ",
                width=3,
                height=1,
                command=lambda r=row, c=col: place_ship(r, c)
            )

            button.grid(
                row=row,
                column=col,
                padx=2,
                pady=2
            )

            button_row.append(button)

        buttons.append(button_row)

    update_status()
