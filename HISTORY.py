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


class HistoryManager:
    def log_result(self, result):
        game_number = self.get_next_game_number()
        with open("tic_tac_toe_history.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([game_number, result, datetime.now().strftime("%Y-%m-%d %H:%M:%S")])

    def get_next_game_number(self):
        try:
            with open("tic_tac_toe_history.csv", "r") as file:
                reader = csv.reader(file)
                game_number = sum(1 for _ in reader) - 1  # Count the number of rows
                return game_number + 1  # Increment for the next game
        except FileNotFoundError:
            return 1  # Start with game number 1 if no file exists

    def read_game_history(self):
        history_data = []
        try:
            with open("tic_tac_toe_history.csv", "r") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    history_data.append(row)
        except FileNotFoundError:
            return None
        return history_data
