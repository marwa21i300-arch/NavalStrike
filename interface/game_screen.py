
import tkinter as tk
from tkinter import messagebox
import random

from game.board import Board

# ---------------------------------
# NAVAL STRIKE THEME
# ---------------------------------

NAVY = "#071522"
PANEL = "#10263A"
METAL = "#263B4E"
SEA = "#07345A"
GRID = "#26749B"
WHITE = "#EAF5FF"
CYAN = "#31D9ED"
GREEN = "#39F58B"
RED = "#FF4949"
GRAY = "#A9B8C5"
GOLD = "#FFC857"

SHIP_COLORS = {
    "Carrier": "#D7B56D",
    "Battleship": "#B9C4C5",
    "Cruiser": "#68B7C9",
    "Submarine": "#A3AEB7",
    "Destroyer": "#91B6C1"
}

SHIP_SIZES = {
    "Carrier": 5,
    "Battleship": 4,
    "Cruiser": 3,
    "Submarine": 3,
    "Destroyer": 2
}

CELL = 32
GRID_SIZE = 10
BOARD_SIZE = CELL * GRID_SIZE

LEFT_X = 38
RIGHT_X = 430
BOARD_Y = 174
SIDE_X = 820


def show_game_screen(window, player, player_board):

    for widget in window.winfo_children():
        widget.destroy()

    window.configure(bg=NAVY)
    window.geometry("1120x760")
    window.resizable(False, False)

    computer_board = Board()
    computer_board.place_computer_ships()

    player_attacked = set()
    computer_attacked = set()

    game_over = False
    shots = 0
    hits = 0
    sunk = 0

    # ---------------------------------
    # MAIN CANVAS
    # ---------------------------------

    canvas = tk.Canvas(
        window,
        width=1120,
        height=760,
        bg=NAVY,
        highlightthickness=0
    )
    canvas.pack(fill="both", expand=True)

    status_text = f"{player.upper()} - SELECT AN ENEMY LOCATION"

    # ---------------------------------
    # DRAW SHIP
    # ---------------------------------

    def draw_ship(board_x, board_y, ship):

        positions = ship.positions

        if not positions:
            return

        rows = [p[0] for p in positions]
        cols = [p[1] for p in positions]

        min_row = min(rows)
        max_row = max(rows)
        min_col = min(cols)
        max_col = max(cols)

        x1 = board_x + min_col * CELL
        y1 = board_y + min_row * CELL

        x2 = board_x + (max_col + 1) * CELL
        y2 = board_y + (max_row + 1) * CELL

        horizontal = min_row == max_row

        color = SHIP_COLORS.get(
            getattr(ship, "name", "Destroyer"),
            "#AABBC8"
        )

        # Hull shape
        if horizontal:

            cy = (y1 + y2) / 2

            points = [
                x1 + 3, cy,
                x1 + 10, y1 + 5,
                x2 - 10, y1 + 5,
                x2 - 3, cy,
                x2 - 10, y2 - 5,
                x1 + 10, y2 - 5
            ]

            canvas.create_polygon(
                points,
                fill=color,
                outline="#F4E3B2",
                width=2
            )

            # Ship deck
            canvas.create_rectangle(
                x1 + 12, y1 + 10,
                x2 - 12, y2 - 10,
                fill="#596F7A",
                outline="#D7E1E4",
                width=1
            )

            # Deck details
            canvas.create_line(
                x1 + 15, cy,
                x2 - 15, cy,
                fill="#E5D7A9",
                width=2
            )

            canvas.create_rectangle(
                x1 + 17, cy - 5,
                x1 + 28, cy + 5,
                fill="#253D4D",
                outline="#E6E6D0"
            )

            canvas.create_oval(
                x1 + 6, cy - 3,
                x1 + 11, cy + 3,
                fill=GOLD,
                outline=""
            )

            canvas.create_oval(
                x2 - 11, cy - 3,
                x2 - 6, cy + 3,
                fill=GOLD,
                outline=""
            )

        else:

            cx = (x1 + x2) / 2

            points = [
                cx, y1 + 3,
                x2 - 5, y1 + 10,
                x2 - 5, y2 - 10,
                cx, y2 - 3,
                x1 + 5, y2 - 10,
                x1 + 5, y1 + 10
            ]

            canvas.create_polygon(
                points,
                fill=color,
                outline="#F4E3B2",
                width=2
            )

            canvas.create_rectangle(
                x1 + 10, y1 + 14,
                x2 - 10, y2 - 14,
                fill="#596F7A",
                outline="#D7E1E4"
            )

            canvas.create_line(
                cx, y1 + 15,
                cx, y2 - 15,
                fill="#E5D7A9",
                width=2
            )

            canvas.create_rectangle(
                cx - 5, y1 + 18,
                cx + 5, y1 + 30,
                fill="#253D4D",
                outline="#E6E6D0"
            )

        # Small deck markings
        canvas.create_text(
            (x1 + x2) / 2,
            (y1 + y2) / 2,
            text="✦",
            fill="#F9F0CF",
            font=("Arial", 9, "bold")
        )

    # ---------------------------------
    # DRAW OCEAN BOARD
    # ---------------------------------

    def draw_board(board_x, board_y, title, board, show_ships):

        canvas.create_rectangle(
            board_x - 12,
            board_y - 48,
            board_x + BOARD_SIZE + 12,
            board_y + BOARD_SIZE + 12,
            fill="#172D40",
            outline="#647F94",
            width=3
        )

        canvas.create_text(
            board_x + BOARD_SIZE / 2,
            board_y - 27,
            text=title,
            fill=GREEN,
            font=("Arial", 16, "bold")
        )

        # Column labels
        for col in range(10):
            canvas.create_text(
                board_x + col * CELL + CELL / 2,
                board_y - 12,
                text=chr(65 + col),
                fill=WHITE,
                font=("Arial", 10, "bold")
            )

        # Ocean cells and grid
        for row in range(10):
            for col in range(10):

                x1 = board_x + col * CELL
                y1 = board_y + row * CELL

                x2 = x1 + CELL
                y2 = y1 + CELL

                canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill=SEA,
                    outline=GRID,
                    width=1
                )

                # Ocean texture
                canvas.create_line(
                    x1 + 5, y1 + 8,
                    x1 + 17, y1 + 8,
                    fill="#12466A",
                    width=1
                )

                canvas.create_line(
                    x1 + 12, y1 + 23,
                    x1 + 26, y1 + 23,
                    fill="#155078",
                    width=1
                )

        # Row labels
        for row in range(10):
            canvas.create_text(
                board_x - 17,
                board_y + row * CELL + CELL / 2,
                text=str(row + 1),
                fill=WHITE,
                font=("Arial", 10, "bold")
            )

        # Draw ships
        if show_ships:
            for ship in board.ships:
                draw_ship(board_x, board_y, ship)

        # Draw hits and misses
        attacked = (
            player_attacked if board is computer_board
            else computer_attacked
        )

        for row, col in attacked:

            cx = board_x + col * CELL + CELL / 2
            cy = board_y + row * CELL + CELL / 2

            target = board.grid[row][col]

            if target is not None:

                canvas.create_line(
                    cx - 9, cy - 9,
                    cx + 9, cy + 9,
                    fill=RED,
                    width=3
                )

                canvas.create_line(
                    cx + 9, cy - 9,
                    cx - 9, cy + 9,
                    fill=RED,
                    width=3
                )

            else:

                canvas.create_oval(
                    cx - 5, cy - 5,
                    cx + 5, cy + 5,
                    outline=GRAY,
                    width=2
                )

    # ---------------------------------
    # DRAW COMPLETE GAME SCREEN
    # ---------------------------------

    def draw_screen():

        canvas.delete("all")

        # Header
        canvas.create_rectangle(
            0, 0, 1120, 105,
            fill="#142B40",
            outline="#536B80",
            width=3
        )

        canvas.create_text(
            560, 35,
            text="⚓ NAVAL STRIKE",
            fill=WHITE,
            font=("Arial", 30, "bold")
        )

        canvas.create_text(
            560, 76,
            text="COMMAND THE OCEAN. WIN THE BATTLE.",
            fill=CYAN,
            font=("Arial", 11, "bold")
        )

        # Player information
        canvas.create_rectangle(
            25, 115, 375, 158,
            fill=PANEL,
            outline=CYAN,
            width=2
        )

        canvas.create_text(
            200, 137,
            text=f"COMMANDER: {player.upper()}",
            fill=WHITE,
            font=("Arial", 13, "bold")
        )

        # Status
        canvas.create_rectangle(
            390, 115, 790, 158,
            fill="#061A26",
            outline=GREEN,
            width=2
        )

        canvas.create_text(
            590, 137,
            text=status_text,
            fill=GREEN,
            font=("Arial", 11, "bold")
        )

        # Turn number
        canvas.create_rectangle(
            805, 115, 1095, 158,
            fill=PANEL,
            outline=CYAN,
            width=2
        )

        canvas.create_text(
            950, 137,
            text="BATTLE IN PROGRESS",
            fill=GREEN,
            font=("Arial", 12, "bold")
        )

        # Boards
        draw_board(
            LEFT_X, BOARD_Y,
            "YOUR FLEET",
            player_board,
            True
        )

        # Enemy ships shown only when sunk
        draw_board(
            RIGHT_X, BOARD_Y,
            "ENEMY FLEET",
            computer_board,
            False
        )

        # Reveal only fully sunk enemy ships
        for ship in computer_board.ships:
            if ship.is_sunk():
                draw_ship(RIGHT_X, BOARD_Y, ship)

        # Fleet legend
        canvas.create_rectangle(
            SIDE_X, 174, 1095, 425,
            fill=PANEL,
            outline="#71899A",
            width=2
        )

        canvas.create_text(
            957, 193,
            text="FLEET LEGEND",
            fill=CYAN,
            font=("Arial", 14, "bold")
        )

        y = 222

        for name, size in SHIP_SIZES.items():

            color = SHIP_COLORS[name]

            canvas.create_rectangle(
                SIDE_X + 12, y - 10,
                SIDE_X + 48, y + 10,
                fill=color,
                outline=WHITE
            )

            canvas.create_text(
                SIDE_X + 140, y,
                text=f"{name.upper()}  ({size})",
                fill=WHITE,
                font=("Arial", 9, "bold")
            )

            y += 37

        # Statistics
        canvas.create_rectangle(
            SIDE_X, 440, 1095, 565,
            fill="#061A26",
            outline=GREEN,
            width=2
        )

        canvas.create_text(
            957, 458,
            text="BATTLE STATISTICS",
            fill=GREEN,
            font=("Arial", 13, "bold")
        )

        canvas.create_text(
            957, 483,
            text=f"SHOTS FIRED: {shots}",
            fill=WHITE,
            font=("Arial", 11, "bold")
        )

        canvas.create_text(
            957, 507,
            text=f"DIRECT HITS: {hits}",
            fill=WHITE,
            font=("Arial", 11, "bold")
        )

        canvas.create_text(
            957, 531,
            text=f"SHIPS SUNK: {sunk}/5",
            fill=GREEN,
            font=("Arial", 11, "bold")
        )

        # Bottom status panel
        canvas.create_rectangle(
            25, 590, 790, 715,
            fill="#071B2A",
            outline="#647F94",
            width=3
        )

        canvas.create_text(
            405, 613,
            text="COMBAT LOG",
            fill=CYAN,
            font=("Arial", 14, "bold")
        )

        canvas.create_text(
            405, 660,
            text=status_text,
            fill=GREEN,
            font=("Arial", 12, "bold"),
            width=700
        )

        # Attack instruction
        canvas.create_text(
            950, 605,
            text="SELECT A CELL",
            fill=CYAN,
            font=("Arial", 12, "bold")
        )

        canvas.create_rectangle(
            840, 630, 1075, 700,
            fill="#9B541B",
            outline=GOLD,
            width=3
        )

        canvas.create_text(
            957, 665,
            text="FIRE / ATTACK",
            fill=WHITE,
            font=("Arial", 15, "bold")
        )

        # Make enemy grid clickable
        if not game_over:
            canvas.tag_bind(
                "enemy_grid",
                "<Button-1>",
                on_enemy_click
            )

        # Invisible clickable overlay on enemy board
        if not game_over:
            for row in range(10):
                for col in range(10):

                    x1 = RIGHT_X + col * CELL
                    y1 = BOARD_Y + row * CELL

                    cell_id = canvas.create_rectangle(
                        x1, y1,
                        x1 + CELL, y1 + CELL,
                        fill="",
                        outline="",
                        tags=("enemy_grid",)
                    )

    # ---------------------------------
    # GAME FUNCTIONS
    # ---------------------------------

    def finish_game(winner):

        nonlocal game_over, status_text

        game_over = True

        if winner == "player":

            status_text = "VICTORY! ENEMY FLEET DESTROYED"

        else:

            status_text = "DEFEAT! YOUR FLEET WAS DESTROYED"

        draw_screen()

        if winner == "player":
            messagebox.showinfo(
                "VICTORY",
                f"Congratulations {player}! You won!"
            )
        else:
            messagebox.showinfo(
                "GAME OVER",
                "The computer has won the battle."
            )

    def computer_attack():

        nonlocal status_text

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
            status_text = "ENEMY HIT! YOUR SHIP IS DAMAGED"

        else:

            status_text = "ENEMY MISSED!"

        draw_screen()

        if all(ship.is_sunk() for ship in player_board.ships):
            finish_game("computer")

    def attack(row, col):

        nonlocal shots, hits, sunk, status_text

        if game_over or (row, col) in player_attacked:
            return

        player_attacked.add((row, col))
        shots += 1

        target = computer_board.grid[row][col]

        if target is not None:

            target.hits.append((row, col))
            hits += 1

            if target.is_sunk():
                sunk += 1
                status_text = "ENEMY SHIP DESTROYED!"
            else:
                status_text = "DIRECT HIT! ENEMY SHIP DAMAGED"

        else:

            status_text = "MISS! WATER TARGET"

        draw_screen()

        if all(ship.is_sunk() for ship in computer_board.ships):
            finish_game("player")
            return

        window.after(700, computer_attack)

    def on_enemy_click(event):

        if game_over:
            return

        col = (event.x - RIGHT_X) // CELL
        row = (event.y - BOARD_Y) // CELL

        if 0 <= row < 10 and 0 <= col < 10:
            attack(row, col)

    # ---------------------------------
    # START GAME
    # ---------------------------------

    draw_screen()
