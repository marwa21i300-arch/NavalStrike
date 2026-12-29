
import tkinter as tk

from game.board import Board
from game.game_manager import GameManager
from game.sound_manager import play_sound


def show_game_screen(window, player, player_board):

    for widget in window.winfo_children():
        widget.destroy()

    computer_board = Board()
    computer_board.place_computer_ships()

    manager = GameManager(player, player_board, computer_board)

    heading = tk.Label(
        window,
        text="NAVAL STRIKE - BATTLE",
        font=("Arial", 22, "bold")
    )
    heading.pack(pady=8)

    # FLEET PROGRESS SECTION
    progress_frame = tk.Frame(window)
    progress_frame.pack(fill="x", padx=65, pady=5)

    def create_progress_row(parent, title, color):
        row = tk.Frame(parent)
        row.pack(fill="x", pady=5)

        label = tk.Label(
            row,
            text=title,
            font=("Arial", 11, "bold")
        )
        label.pack(side="left")

        count = tk.Label(
            row,
            text="0/5 destroyed",
            font=("Arial", 10, "bold"),
            fg=color
        )
        count.pack(side="right")

        bar = tk.Canvas(
            parent,
            height=12,
            bg="#dddddd",
            highlightthickness=0
        )
        bar.pack(fill="x", pady=(0, 5))

        return count, bar

    player_count, player_bar = create_progress_row(
        progress_frame, "YOUR FLEET", "#C0392B"
    )

    computer_count, computer_bar = create_progress_row(
        progress_frame, "COMPUTER FLEET", "#2471A3"
    )

    def update_progress():

        player_destroyed = sum(
            1 for ship in player_board.ships if ship.is_sunk()
        )

        computer_destroyed = sum(
            1 for ship in computer_board.ships if ship.is_sunk()
        )

        player_count.config(
            text=f"{player_destroyed}/5 destroyed"
        )

        computer_count.config(
            text=f"{computer_destroyed}/5 destroyed"
        )

        player_bar.delete("all")
        player_bar.create_rectangle(
            0, 0,
            player_bar.winfo_width() * player_destroyed / 5,
            12,
            fill="#C0392B",
            outline=""
        )

        computer_bar.delete("all")
        computer_bar.create_rectangle(
            0, 0,
            computer_bar.winfo_width() * computer_destroyed / 5,
            12,
            fill="#2471A3",
            outline=""
        )

    status = tk.Label(
        window,
        text=f"{player}'s turn — choose a target!",
        font=("Arial", 12, "bold")
    )
    status.pack(pady=5)

    boards_frame = tk.Frame(window)
    boards_frame.pack(pady=10)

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

    # SOUND SETTINGS
    # Approximate durations in milliseconds.
    SOUND_DURATION = {
        "miss": 550,
        "attack": 500,
        "sunk": 1200
    }

    def play_result_sound(result):

        if result == "miss":
            sound_name = "miss"

        elif result == "sunk":
            sound_name = "sunk"

        else:
            sound_name = "attack"

        play_sound(sound_name)

        return SOUND_DURATION[sound_name]

    def disable_computer_board():
        for row in computer_buttons:
            for button in row:
                button.config(state="disabled")

    def enable_computer_board():
        for r in range(10):
            for c in range(10):
                if (r, c) not in manager.player_attacked:
                    computer_buttons[r][c].config(state="normal")

    def show_attack_result(button, result):

        if result["result"] == "miss":
            button.config(
                text="O",
                bg="lightgray",
                disabledforeground="black",
                state="disabled"
            )
        else:
            button.config(
                text="X",
                bg="lightcoral",
                disabledforeground="black",
                state="disabled"
            )

    # GAME OVER SCREEN
    def show_game_over(winner):

        if winner == player:
            play_sound("victory")
        else:
            play_sound("defeat")

        for widget in window.winfo_children():
            widget.destroy()

        if winner == player:
            title_text = "VICTORY!"
            message_text = (
                f"Congratulations, {player}!\n"
                "You defeated the computer."
            )
            title_color = "darkgreen"
        else:
            title_text = "DEFEAT!"
            message_text = "The computer destroyed all your ships."
            title_color = "darkred"

        frame = tk.Frame(window)
        frame.pack(expand=True)

        tk.Label(
            frame,
            text=title_text,
            font=("Arial", 30, "bold"),
            fg=title_color
        ).pack(pady=20)

        tk.Label(
            frame,
            text=message_text,
            font=("Arial", 14),
            justify="center"
        ).pack(pady=15)

        def replay():
            from interface.placement import show_placement
            show_placement(window, player)

        def main_menu():
            for widget in window.winfo_children():
                widget.destroy()

            from interface.menu import create_menu
            create_menu(window)

        tk.Button(
            frame,
            text="REPLAY",
            width=22,
            font=("Arial", 12, "bold"),
            command=replay
        ).pack(pady=10)

        tk.Button(
            frame,
            text="MAIN MENU",
            width=22,
            font=("Arial", 12),
            command=main_menu
        ).pack(pady=10)

        tk.Button(
            frame,
            text="EXIT",
            width=22,
            font=("Arial", 12),
            command=window.destroy
        ).pack(pady=10)

    # PLAYER BOARD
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

    # COMPUTER ATTACK
    def computer_attack():

        if manager.game_over:
            return

        target = manager.choose_computer_target()

        if target is None:
            enable_computer_board()
            return

        row, col = target

        result = manager.computer_attack(row, col)

        if not result["valid"]:
            enable_computer_board()
            return

        show_attack_result(player_buttons[row][col], result)
        update_progress()

        if result["result"] == "miss":
            status.config(text="Computer missed!")

        elif result["result"] == "sunk":
            status.config(
                text=f"Computer destroyed your {result['ship']}!"
            )

        else:
            status.config(
                text=f"Computer hit your {result['ship']}!"
            )

        # Play only the sound matching the result.
        duration = play_result_sound(result["result"])

        if manager.game_over:
            window.after(
                duration + 150,
                lambda: show_game_over(manager.winner)
            )
            return

        def restore_player_turn():
            enable_computer_board()
            status.config(
                text=f"{player}'s turn — choose a target!"
            )

        window.after(duration + 150, restore_player_turn)

    # PLAYER ATTACK
    def attack(row, col):

        result = manager.player_attack(row, col)

        if not result["valid"]:
            return

        disable_computer_board()

        show_attack_result(computer_buttons[row][col], result)
        update_progress()

        if result["result"] == "miss":
            status.config(text="You missed!")

        elif result["result"] == "sunk":
            status.config(
                text=f"You destroyed computer's {result['ship']}!"
            )

        else:
            status.config(
                text=f"You hit the computer's {result['ship']}!"
            )

        # No sound for clicking.
        # Play only the result sound.
        duration = play_result_sound(result["result"])

        if manager.game_over:
            window.after(
                duration + 150,
                lambda: show_game_over(manager.winner)
            )
            return

        status.config(text="Computer's turn...")

        window.after(
            duration + 150,
            computer_attack
        )

    # COMPUTER BOARD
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

    tk.Label(
        window,
        text="S = Your ship     X = Hit     O = Miss",
        font=("Arial", 10)
    ).pack(pady=8)

    window.after(100, update_progress)
