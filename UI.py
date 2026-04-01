import time
import tkinter as tk
import tkinter.messagebox as messagebox
from tkinter import ttk
import csv
from datetime import datetime
import random
from PIL import Image, ImageTk
import pygame
from tkinter import PhotoImage  # for icon
from LOGIC import *
from HISTORY import *

class TicTacToeUI:
    def __init__(self, main_instance):
        self.logic = GameLogic()
        self.history_manager = HistoryManager()
        self.main_instance = main_instance
        # for music
        pygame.mixer.init()
        pygame.mixer.music.load("neon-gaming-128925.mp3")
        pygame.mixer.music.play(-1)
        pygame.mixer.music.set_volume(0.5)
        self.music_playing = True
        self.window = tk.Tk()
        self.window.title("Tic Tac Toe")
        # code to display the icon
        self.icon_image = PhotoImage(file="tic-tac-toe.png")
        self.window.iconphoto(True, self.icon_image)
        self.trophy_image = None
        self.volume_slider = None
        self.volume_button = None

        self.background_image = None
        self.last_computer_move = None
        self.buttons_visible = False
        self.last_player_move = None
        self.set_volume = self.set_volume
        self.show_welcome_screen()
        self.undo_performed = False
        self.window.mainloop()

    def show_welcome_screen(self):
        bg_image = Image.open("bga2.jpg")
        bg_image = bg_image.resize((1600, 800), Image.LANCZOS)
        self.background_image = ImageTk.PhotoImage(bg_image)

        self.welcome_screen = tk.Frame(self.window, bg="Black", width=800, height=800)
        self.welcome_screen.pack(fill="both", expand=True)

        bg_label = tk.Label(self.welcome_screen, image=self.background_image)
        bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        welcome_label = tk.Label(self.welcome_screen, text="Welcome to Tic Tac Toe!", font=("Algerian", 50, "bold"),
                                 bg="#FADFA1", fg="purple")
        welcome_label.pack(pady=30)

        new_game_button = tk.Button(self.welcome_screen, text="New Game", relief="ridge", borderwidth=6,
                                    font=("Bernard MT Condensed", 30, "bold"), bg="#EB3678",
                                    fg="#2BFFBA",
                                    command=self.show_mode_selection)
        new_game_button.pack(pady=15)

        history_button = tk.Button(self.welcome_screen, text="View History", relief="ridge", borderwidth=6,
                                   font=("Bernard MT Condensed", 30, "bold"), bg="#EB3678",
                                   fg="#2BFFBA", command=self.view_history)
        history_button.pack(pady=15)

        game_options_button = tk.Button(self.welcome_screen, text="Game Options", relief="ridge", borderwidth=6,
                                        font=("Bernard MT Condensed", 30, "bold"), bg="#EB3678",
                                        fg="#2BFFBA", command=self.home_toggle_buttons)
        game_options_button.pack(pady=15)

        self.music_button = tk.Button(self.welcome_screen, text="Stop music", relief='groove', borderwidth=5,
                                      command=self.toggle_music, bg="#6EACDA",
                                      fg="#FF2428")
        self.volume_button = tk.Button(self.welcome_screen, text="Adjust Volume", relief='groove', borderwidth=5,
                                       command=self.toggle_volume_slider,
                                       bg="#6EACDA", fg="#FF2428")
        self.exit_button = tk.Button(self.welcome_screen, text="Exit Game", relief='groove', borderwidth=5,
                                     command=self.window.quit, bg="#6EACDA", fg="#FF2428")

        self.volume_slider = tk.Scale(self.welcome_screen, from_=0, to=100, orient="horizontal",
                                      command=self.set_volume, bg="#6EACDA", fg="#FF2428")
        self.volume_slider.set(50)
        self.home_buttons_visible = False
        self.volume_slider.pack_forget()
        self.music_button.pack_forget()
        self.volume_button.pack_forget()
        self.exit_button.pack_forget()

    def home_toggle_buttons(self):
        if self.home_buttons_visible:
            # If buttons are visible, hide them
            self.music_button.pack_forget()
            self.volume_button.pack_forget()
            self.exit_button.pack_forget()
            self.volume_slider.pack_forget()
        else:
            # Show the buttons
            self.music_button.pack(pady=10)
            self.volume_button.pack(pady=10)
            self.exit_button.pack(pady=10)

        self.home_buttons_visible = not self.home_buttons_visible

    def toggle_music(self):
        if self.music_playing:
            self.stop_music()
            self.music_button.config(text="Play Music")
        else:
            self.play_music()
            self.music_button.config(text="Stop Music")

    def toggle_volume_slider(self):
        # Method to show or hide the volume slider
        if self.volume_slider.winfo_ismapped():
            self.volume_slider.pack_forget()  # Hide slider
        else:
            self.volume_slider.pack(pady=10)  # Show slider

    def play_music(self):
        if not self.music_playing:  # **Check if music is already playing**
            pygame.mixer.music.load("neon-gaming-128925.mp3")  # **Add your music file path**
            pygame.mixer.music.play(-1)  # **Play music indefinitely**
            self.music_playing = True

    def stop_music(self):
        if self.music_playing:  # **Check if music is playing**
            pygame.mixer.music.stop()  # **Stop music**
            self.music_playing = False

    def set_volume(self, volume):
        # Convert the scale value to a volume level (0.0 to 1.0)
        volume_level = int(volume) / 100
        pygame.mixer.music.set_volume(volume_level)

    def show_mode_selection(self):
        self.welcome_screen.destroy()

        bg_image = Image.open("bga1.jpg")
        bg_image = bg_image.resize((1600, 800), Image.LANCZOS)
        self.background_image = ImageTk.PhotoImage(bg_image)

        self.mode_screen = tk.Frame(self.window, bg="#ED6BFF", width=800, height=600)
        self.mode_screen.pack(fill="both", expand=True)

        bg_label = tk.Label(self.mode_screen, image=self.background_image)
        bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        mode_label = tk.Label(self.mode_screen, text="Select Mode", font=("Arial", 40, "bold"), bg="#ED6BFF",
                              fg="#444AFF")
        mode_label.pack(padx=90, pady=30)

        pvp_button = tk.Button(self.mode_screen, text="Player vs Player", relief="ridge", borderwidth=7,
                               font=("Algerian", 30, "bold"), bg="red", fg="yellow",
                               command=lambda: self.start_game(True))
        pvp_button.pack(padx=90, pady=20)

        vs_computer_button = tk.Button(self.mode_screen, text="Player vs Computer", relief="ridge", borderwidth=7,
                                       font=("Algerian", 30, "bold"), bg="red",
                                       fg="yellow", command=lambda: self.start_game(False))
        vs_computer_button.pack(padx=90, pady=30)
        back_button = tk.Button(self.mode_screen, text="Back", relief="ridge", borderwidth=4,
                                font=("Algerian", 30, "bold"), bg="red", fg="yellow",
                                command=self.back_from_init)
        back_button.pack()

    def start_game(self, pvp_mode):
        self.mode_screen.destroy()

        if pvp_mode:
            self.show_name_input(pvp_mode=True)
        else:
            self.show_name_input(pvp_mode=False)

    def show_name_input(self, pvp_mode):
        self.window.geometry("800x600")

        bg_image = Image.open("bga.jpg")
        bg_image = bg_image.resize((1600, 800), Image.LANCZOS)
        self.background_image = ImageTk.PhotoImage(bg_image)

        self.name_frame = tk.Frame(self.window, width=800, height=600)
        self.name_frame.pack(fill="both", expand=True)

        bg_label = tk.Label(self.name_frame, image=self.background_image)
        bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        tk.Label(self.name_frame, text="Player 1 Name (X):", font=("Ariel", 20, "bold"), fg="purple",
                 bg="lightblue").grid(row=0, column=0, padx=20, pady=20)
        self.player1_name_entry = tk.Entry(self.name_frame, width="40")
        self.player1_name_entry.grid(row=0, column=1, padx=20, pady=20)

        if pvp_mode:
            tk.Label(self.name_frame, text="Player 2 Name (O):", font=("Ariel", 20, "bold"), fg="purple",
                     bg="lightblue").grid(row=1, column=0, padx=20, pady=20)
            self.player2_name_entry = tk.Entry(self.name_frame, width="40")
            self.player2_name_entry.grid(row=1, column=1, padx=20, pady=20)

            start_button = tk.Button(self.name_frame, text="Start Game", width=20, height=2,
                                     font=("Ariel", 15, "bold"), bg="#8884FF", fg="yellow",
                                     command=self.initialize_game)

        else:
            self.player2_name_entry = None
            difficulty_label = tk.Label(self.name_frame, text="Select Difficulty:", font=("Ariel", 20, "bold"),
                                        fg="purple", bg="lightblue")
            difficulty_label.grid(row=1, column=0, padx=20, pady=20)
            self.difficulty_var = tk.StringVar(value="Easy")
            difficulty_dropdown = tk.OptionMenu(self.name_frame, self.difficulty_var, "Easy", "Medium", "Hard")
            difficulty_dropdown.grid(row=1, column=1, padx=20, pady=20)
            start_button = tk.Button(self.name_frame, text="Start Game", width=20, height=2,
                                     font=("Ariel", 15, "bold"), bg="#8884FF", fg="yellow",
                                     command=lambda: self.initialize_game(pvp_mode=False))

        start_button.grid(row=2, columnspan=2, pady=20)

    def initialize_game(self, pvp_mode=True):
        self.player1 = self.player1_name_entry.get()
        self.player2 = self.player2_name_entry.get() if pvp_mode else "Computer"

        if not self.player1 or (pvp_mode and not self.player2):
            messagebox.showerror("Error", "Please enter both player names")
            return
        if self.player1 == self.player2:
            messagebox.showerror("Error", "Please enter different names")
            return

        self.name_frame.destroy()

        self.create_game_board()
        self.logic.reset_game()
        self.pvp_mode = pvp_mode
        self.current_turn = self.player1
        self.update_turn_label()

    def back_from_init(self):
        self.mode_screen.destroy()
        self.show_welcome_screen()

    def create_game_board(self):

        self.turn_label = tk.Label(self.window, text="Your Turn", font=("Arial", 20), fg="blue")
        self.turn_label.pack()

        self.board_frame = tk.Frame(self.window)
        self.board_frame.pack(pady=15)
        self.buttons = []

        for i in range(9):
            button = tk.Button(self.board_frame, text="", font=("Arial", 24), width=5, height=2,
                               command=lambda i=i: self.on_button_click(i), bg="light green", )
            button.grid(row=i // 3, column=i % 3)
            self.buttons.append(button)

        self.side_button = tk.Button(self.window, text="☰", relief="ridge", borderwidth=5, font=("Arial", 13, "bold"),
                                     bg="red", fg="yellow",
                                     command=self.toggle_buttons)
        self.side_button.pack(pady=8)

        self.play_again_button = tk.Button(self.window, text="Play Again", relief="ridge", borderwidth=5,
                                           font=("Arial", 13, "bold"), bg="red",
                                           fg="yellow", command=lambda: self.reset_game(self.side_button))

        self.home_button = tk.Button(self.window, text="Home", relief="ridge", borderwidth=5,
                                     font=("Arial", 13, "bold"), bg="red", fg="yellow",
                                     command=self.go_to_home)

        self.undo_button = tk.Button(self.window, text="Undo", relief="ridge", borderwidth=5,
                                     font=("Arial", 13, "bold"), bg="red", fg="yellow",
                                     command=self.undo_move)

    def toggle_buttons(self):
        if self.buttons_visible:
            # If buttons are visible, hide them
            self.play_again_button.pack_forget()
            self.home_button.pack_forget()
            self.undo_button.pack_forget()
            self.buttons_visible = False
        else:
            # If buttons are hidden, show them
            self.play_again_button.pack(pady=10)
            self.home_button.pack(pady=10)
            self.undo_button.pack(pady=10)
            self.buttons_visible = True
            self.window.after(6000, self.hide_buttons)

    def hide_buttons(self):
        if self.buttons_visible:
            self.play_again_button.pack_forget()
            self.home_button.pack_forget()
            self.undo_button.pack_forget()
            self.buttons_visible = False

    def create_button_frame(self):
        self.button_frame = tk.Frame(self.window)
        self.button_frame.pack(pady=10)

        play_again_button = tk.Button(self.button_frame, text="Play Again", relief="ridge", borderwidth=5,
                                      font=("Arial", 15, "bold"), bg="red",
                                      fg="yellow", command=lambda: self.reset_game(self.side_button))
        play_again_button.pack(pady=10)

        home_button = tk.Button(self.button_frame, text="Home", relief="ridge", borderwidth=5,
                                font=("Arial", 15, "bold"), bg="red", fg="yellow",
                                command=self.go_to_home)
        home_button.pack(pady=10)

        self.undo_button = tk.Button(self.button_frame, text="Undo", relief="ridge", borderwidth=5,
                                     font=("Arial", 15, "bold"), bg="red", fg="yellow",
                                     command=self.undo_move)
        self.undo_button.pack(pady=10)

    def destroy_button_frame(self):
        if self.button_frame is not None:
            self.button_frame.destroy()
            self.button_frame = None

    def on_button_click(self, index):
        if self.logic.board[index] == "":
            self.logic.undo_stack.append(index)
            mark = "X" if self.current_turn == self.player1 else "O"
            self.buttons[index].config(text=mark)
            self.logic.update_board(index, mark)
            self.last_player_move = index
            winner_combo = self.logic.check_winner()
            if winner_combo:
                self.highlight_winning_combo(winner_combo)
                self.show_winner()
                return

            if self.logic.is_draw():
                self.show_draw()
                return
            self.undo_performed = False  # Reset undo flag after a move
            self.switch_turn()

            if not self.pvp_mode and self.current_turn == self.player2:
                self.computer_move()

    def computer_move(self):
        if self.difficulty_var.get() == "Easy":
            move = self.logic.computer_move_easy()
        elif self.difficulty_var.get() == "Medium":
            move = self.logic.computer_move_medium()
        else:
            move = self.logic.computer_move_hard()

        self.logic.undo_stack.append(move)
        self.buttons[move].config(text="O")
        self.logic.update_board(move, "O")

        winner_combo = self.logic.check_winner()
        if winner_combo:
            winner = self.player1 if self.current_turn == self.player1 else self.player2
            self.highlight_winning_combo(winner_combo)
            if winner == self.player1:
                self.undo_button.config(state=tk.DISABLED)
                self.show_winner()
            else:
                self.undo_button.config(state=tk.DISABLED)
                messagebox.showinfo("Game Over", f"{winner} wins!")
                self.history_manager.log_result(str(winner) + " " + "wins")
                self.show_post_game_options()
            return

        if self.logic.is_draw():
            self.show_draw()
            return

        self.switch_turn()

    def switch_turn(self):
        self.current_turn = self.player1 if self.current_turn == self.player2 else self.player2
        self.update_turn_label()

    def update_turn_label(self):
        self.turn_label.config(text=f"{self.current_turn}'s Turn")

    def undo_move(self):
        if not self.undo_performed:
            last_move = self.logic.undo_move()
            if last_move is not None:
                self.buttons[last_move].config(text="")
                self.undo_performed = True
                if not self.pvp_mode and self.last_player_move is not None:
                    self.buttons[self.last_player_move].config(text="")
                    self.logic.board[self.last_player_move] = ""
                    self.last_player_move = None
                elif self.pvp_mode:
                    self.switch_turn()
        else:
            messagebox.showinfo("Invalid", "You cannot undo twice in a row.")

    def highlight_winning_combo(self, combo):
        for index in combo:
            self.buttons[index].config(bg="yellow")

    def show_winner(self):
        winner = self.player1 if self.current_turn == self.player1 else self.player2
        messagebox.showinfo("Game Over", f"{winner} wins!")
        if winner == self.player1:
            self.display_trophy()
        elif winner == self.player2:
            self.display_trophy()
        self.history_manager.log_result(str(winner) + " " + "wins")
        self.show_post_game_options()
        self.winner = str(winner) + " " + "wins"

    def show_draw(self):
        self.undo_button.config(state=tk.DISABLED)
        messagebox.showinfo("Game Over", "It's a draw!")
        self.history_manager.log_result("Draw")
        self.show_post_game_options()

    def show_post_game_options(self):
        post_game_frame = tk.Frame(self.window)
        post_game_frame.pack()
        self.side_button.destroy()
        play_again_button = tk.Button(post_game_frame, text="Play Again", relief="ridge", borderwidth=5,
                                      font=("Arial", 15, "bold"), bg="red",
                                      fg="yellow", command=lambda: self.reset_game(post_game_frame))
        play_again_button.pack(pady=15)

        view_history_button = tk.Button(post_game_frame, text="View History", relief="ridge", borderwidth=5,
                                        font=("Arial", 15, "bold"), bg="red",
                                        fg="yellow", command=self.view_history)
        view_history_button.pack(pady=15)

        home_button = tk.Button(post_game_frame, text="Home", relief="ridge", borderwidth=5, font=("Arial", 15, "bold"),
                                bg="red", fg="yellow",
                                command=self.go_to_home)
        home_button.pack(pady=15)

    def go_to_home(self):
        if hasattr(self, 'post_game_frame'):
            self.post_game_frame.destroy()
        self.board_frame.destroy()
        self.turn_label.pack_forget()
        self.undo_button.pack_forget()
        self.logic.undo_stack.clear()
        self.show_welcome_screen()

    def reset_game(self, post_game_frame):
        self.undo_button.config(state=tk.NORMAL)
        post_game_frame.destroy()
        self.side_button = tk.Button(self.window, text="☰", relief="ridge", borderwidth=5, font=("Arial", 13, "bold"),
                                     bg="red", fg="yellow",
                                     command=self.toggle_buttons)
        self.side_button.pack(pady=8)
        self.logic.reset_game()
        self.clear_buttons()
        self.current_turn = self.player1
        self.update_turn_label()

    def clear_buttons(self):
        for button in self.buttons:
            button.config(text="", state=tk.NORMAL, bg="light green")

    def display_trophy(self):
        self.undo_button.config(state=tk.DISABLED)
        trophy_window = tk.Toplevel(self.window)
        trophy_window.title("Winner!")
        trophy_window.state("zoomed")
        trophy_label = tk.Label(trophy_window, text="🏆 Congratulations!", font=("Algerian", 60), bg="blue", fg="yellow",
                                width=300, height=300)
        trophy_label.pack()

    def view_history(self):
        self.history_data = self.history_manager.read_game_history()
        if self.history_data:
            root = tk.Tk()
            root.title("Game History")
            root.geometry("800x600")

            root.grid_rowconfigure(1, weight=1)
            root.grid_columnconfigure(0, weight=1)

            # Create the options frame for sorting controls
            options_frame = tk.Frame(root)
            options_frame.grid(row=0, column=0, padx=10, pady=10)

            options_frame.grid_columnconfigure(1, weight=1)  # Allow the second column to stretch
            options_frame.grid_columnconfigure(3, weight=1)  # Allow the fourth column to stretch

            # Create the first dropdown for sorting by "Time" or "Player Name"
            ttk.Label(options_frame, text="Sort By:").grid(row=0, column=0, padx=10, sticky="w")
            self.sort_by_options = ['Time', 'Player Name']
            self.sort_by_combo = ttk.Combobox(options_frame, values=self.sort_by_options, state='readonly')
            self.sort_by_combo.set('Time')  # Default selection
            self.sort_by_combo.grid(row=0, column=1, padx=10, sticky="ew")

            # Create the second dropdown for sorting order "Ascending" or "Descending"
            ttk.Label(options_frame, text="Order:").grid(row=0, column=2, padx=10, sticky="w")
            self.order_options = ['Ascending', 'Descending']
            self.order_combo = ttk.Combobox(options_frame, values=self.order_options, state='readonly')
            self.order_combo.set('Ascending')  # Default selection
            self.order_combo.grid(row=0, column=3, padx=10, sticky="ew")

            # Create a button to apply the sorting
            apply_button = tk.Button(options_frame, text="Apply", command=self.apply_sorting)
            apply_button.grid(row=0, column=4, padx=10, sticky="e")
            # Create a Treeview widget
            self.tree = ttk.Treeview(root, columns=("Game Number", "Game Result", "Timestamp"), show="headings")
            self.tree.heading("Game Number", text="GAME NUMBER")
            self.tree.heading("Game Result", text="GAME RESULT")
            self.tree.heading("Timestamp", text="TIMESTAMP")
            # Set columns to stretch and resize dynamically with the window
            self.tree.column("Game Number", anchor="center", stretch=tk.YES)
            self.tree.column("Game Result", anchor="center", stretch=tk.YES)
            self.tree.column("Timestamp", anchor="center", stretch=tk.YES)
            self.tree.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")

            # Ensure the Treeview expands and fills the available space
            root.grid_rowconfigure(1, weight=1)
            root.grid_columnconfigure(0, weight=1)

            self.update_treeview(self.history_data)

            # Bind the resizing event to update the treeview column widths dynamically

            root.mainloop()

        else:
            messagebox.showinfo("History", "No history available.")

    def update_treeview(self, history_data_new):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for entry in history_data_new:
            self.tree.insert("", "end", values=(entry["Game Number"], entry["Game Result"], entry["Timestamp"]))

            # Add color to the rows based on the game result
            for item in self.tree.get_children():
                game_result = self.tree.item(item)["values"][1]
                if game_result == "Draw":
                    self.tree.item(item, tags=("Draw",))
                elif game_result != "Draw":
                    self.tree.item(item, tags=("winner",))

            # Configure the tags with background colors
            self.tree.tag_configure("Draw", background="light yellow")
            self.tree.tag_configure("winner", background="light blue")
            # Pack the treeview into the window

    def apply_sorting(self):
        sort_by = self.sort_by_combo.get()
        order = self.order_combo.get()
        if sort_by == 'Time':
            self.sorted_data = sorted(self.history_data, key=lambda x: x["Timestamp"])
        elif sort_by == 'Player Name':
            self.sorted_data = sorted(self.history_data, key=lambda x: x["Game Result"])

            # If the current order is 'Descending', reverse the sorted data
        if order == 'Descending':
            self.sorted_data.reverse()
        self.update_treeview(self.sorted_data)


    def go_to_home(self):
        for widget in self.window.winfo_children():
            widget.destroy()
        self.show_welcome_screen()

