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
from UI import *


class Main:
    def __init__(self):
        self.ui = TicTacToeUI(self)


if __name__ == "__main__":
    Main()
