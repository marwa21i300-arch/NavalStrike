
import tkinter as tk
from tkinter import messagebox

from game.board import Board
from game.ship import Ship
from interface.game_screen import show_game_screen

NAVY = "#071A2F"
PANEL = "#102B46"
SEA = "#0B3555"
CYAN = "#35C6D9"
WHITE = "#F4F8FB"

SHIPS = [
    ("Carrier", 5),
    ("Battleship", 4),
    ("Cruiser", 3),
    ("Submarine", 3),
    ("Destroyer", 2)
]

SHIP_COLORS = {
    "Carrier": "#F4B942",
    "Battleship": "#E76F51",
    "Cruiser": "#48CAE4",
    "Submarine": "#9B5DE5",
    "Destroyer": "#57CC99"
}


def show_placement(window, player):

    for widget in window.winfo_children():
        widget.destroy()

    player_board = Board()
    buttons = []
    current_ship = 0
    direction = tk.StringVar(value="Horizontal")

    main = tk.Frame(window, bg=NAVY)
    main.pack(expand=True, fill="both")

    tk.Label(
        main,
        text="SHIP DEPLOYMENT",
        font=("Arial", 25, "bold"),
        bg=NAVY,
        fg=WHITE
    ).pack(pady=15)

    tk.Label(
        main,
        text=f"COMMANDER: {player}",
        font=("Arial", 12, "bold"),
        bg=NAVY,
        fg=CYAN
    ).pack()

    status = tk.Label(
        main,
        text="",
        font=("Arial", 13, "bold"),
        bg=NAVY,
        fg=WHITE
    )
    status.pack(pady=12)

    direction_frame = tk.Frame(main, bg=NAVY)
    direction_frame.pack(pady=8)

    tk.Label(
        direction_frame,
        text="SHIP DIRECTION:",
        bg=NAVY,
        fg=WHITE
    ).pack(side="left", padx=10)

    for value in ["Horizontal", "Vertical"]:
        tk.Radiobutton(
            direction_frame,
            text=value,
            variable=direction,
            value=value,
            bg=NAVY,
            fg=WHITE,
            selectcolor=PANEL,
            activebackground=NAVY,
            activeforeground=CYAN
        ).pack(side="left", padx=8)

    # Ship information legend
    ship_info = tk.Frame(main, bg=PANEL)
    ship_info.pack(pady=8)

    for name, size in SHIPS:
        color = SHIP_COLORS[name]

        item = tk.Frame(ship_info, bg=PANEL)
        item.pack(side="left", padx=8)

        tk.Label(
            item,
            text="◆",
            font=("Arial", 16, "bold"),
            fg=color,
            bg=PANEL
        ).pack()

        tk.Label(
            item,
            text=name,
            font=("Arial", 8, "bold"),
            fg=WHITE,
            bg=PANEL
        ).pack()

        tk.Label(
            item,
            text=f"{size} CELLS",
            font=("Arial", 7),
            fg="#A9BFD0",
            bg=PANEL
        ).pack()

    board_frame = tk.Frame(main, bg=PANEL, padx=12, pady=12)
    board_frame.pack(pady=12)

    start_button = tk.Button(
        main,
        text="START BATTLE",
        font=("Arial", 12, "bold"),
        bg=CYAN,
        fg=NAVY,
        width=22,
        height=2,
        state="disabled",
        relief="flat",
        command=lambda: show_game_screen(
            window, player, player_board
        )
    )
    start_button.pack(pady=12)

    def update_status():
        if current_ship < len(SHIPS):
            name, size = SHIPS[current_ship]
            status.config(
                text=f"PLACE {name.upper()} | {size} CELLS"
            )
        else:
            status.config(text="ALL SHIPS DEPLOYED!")
            start_button.config(state="normal")

    def place_ship(row, col):
        nonlocal current_ship

        if current_ship >= len(SHIPS):
            return

        name, size = SHIPS[current_ship]
        ship = Ship(name, size)

        success = player_board.place_ship(
            ship, row, col, direction.get()
        )

        if not success:
            messagebox.showwarning(
                "Invalid Position",
                "Cannot place ship here. Check boundaries and overlaps."
            )
            return

        # Display the ship with its colour and direction
        ship_color = SHIP_COLORS[name]

        for index, (r, c) in enumerate(ship.positions):

            if direction.get() == "Horizontal":
                if index == 0:
                    symbol = "◀"
                elif index == size - 1:
                    symbol = "▶"
                else:
                    symbol = "◆"
            else:
                if index == 0:
                    symbol = "▲"
                elif index == size - 1:
                    symbol = "▼"
                else:
                    symbol = "◆"

            buttons[r][c].config(
                text=symbol,
                bg=ship_color,
                fg="#FFFFFF",
                activebackground=ship_color,
                disabledforeground="#FFFFFF",
                font=("Arial", 12, "bold"),
                relief="raised",
                bd=2,
                state="disabled"
            )

        current_ship += 1
        update_status()

        if current_ship == len(SHIPS):
            messagebox.showinfo(
                "Deployment Complete",
                "All five ships are ready for battle!"
            )

    # Create the 10 x 10 board
    for row in range(10):
        button_row = []

        for col in range(10):
            button = tk.Button(
                board_frame,
                text="",
                width=3,
                height=1,
                bg=SEA,
                fg=WHITE,
                activebackground=CYAN,
                relief="flat",
                cursor="hand2",
                command=lambda r=row, c=col: place_ship(r, c)
            )

            button.grid(row=row, column=col, padx=2, pady=2)
            button_row.append(button)

        buttons.append(button_row)

    update_status()
