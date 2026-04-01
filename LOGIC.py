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


class GameLogic:
    def __init__(self):
        self.board = [""] * 9
        self.undo_stack = []

    def reset_game(self):
        self.board = [""] * 9
        self.undo_stack.clear()

    def update_board(self, index, mark):
        self.board[index] = mark

    def check_winner(self):
        winning_combinations = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
                                (0, 3, 6), (1, 4, 7), (2, 5, 8),
                                (0, 4, 8), (2, 4, 6)]
        for combo in winning_combinations:
            if self.board[combo[0]] == self.board[combo[1]] == self.board[combo[2]] != "":
                return combo
        return None

    def is_draw(self):
        return "" not in self.board

    def undo_move(self, pvp_mode=True):
        if self.undo_stack:
            last_move = self.undo_stack.pop()
            self.board[last_move] = ""
            # Undo the computer's move if it's not Player vs Player mode
            if not pvp_mode and self.undo_stack:
                last_computer_move = self.undo_stack.pop()
                self.board[last_computer_move] = ""
            return last_move
        return None

    def get_available_moves(self):
        return [i for i in range(9) if self.board[i] == ""]

    def minimax(self, is_maximizing):
        winner_combo = self.check_winner()
        if winner_combo:
            return 1 if self.board[winner_combo[0]] == "O" else -1
        if self.is_draw():
            return 0

        available_moves = self.get_available_moves()
        if is_maximizing:
            best_score = -float('inf')
            for move in available_moves:
                self.board[move] = "O"
                score = self.minimax(False)
                self.board[move] = ""
                best_score = max(score, best_score)
            return best_score
        else:
            best_score = float('inf')
            for move in available_moves:
                self.board[move] = "X"
                score = self.minimax(True)
                self.board[move] = ""
                best_score = min(score, best_score)
            return best_score

    def computer_move_hard(self):
        best_score = -float('inf')
        best_move = None
        for move in self.get_available_moves():
            self.board[move] = "O"
            score = self.minimax(False)
            self.board[move] = ""
            if score > best_score:
                best_score = score
                best_move = move
        return best_move

    def computer_move_easy(self):
        return random.choice(self.get_available_moves())

    def computer_move_medium(self):
        for move in self.get_available_moves():
            self.board[move] = "O"
            if self.check_winner():
                self.board[move] = ""
                return move
            self.board[move] = ""

        for move in self.get_available_moves():
            self.board[move] = "X"
            if self.check_winner():
                self.board[move] = ""
                return move
            self.board[move] = ""

        return self.computer_move_easy()
