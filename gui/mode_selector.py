import tkinter as tk

import ttkbootstrap as ttk
from ttkbootstrap.constants import *

from gui.base_window import BaseSecondaryWindow
from gui.quiz_app import QuizApp
from gui.versus_app import VersusApp
from managers.profile_manager import ProfileManager
from managers.language_manager import LanguageManager


class ModeSelector(BaseSecondaryWindow):

    def __init__(self, parent_window):
        self.lang = LanguageManager()
        super().__init__(
            parent_window=parent_window,
            title="SELECT GAME MODE",
            geometry="400x500"
        )
        self.profile_manager = ProfileManager()
        self.profiles_list = []
        self._build_ui()

    def _build_ui(self):
        frame = ttk.Frame(self.window, padding=30)
        frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(
            frame,
            text="CHOOSE MODE",
            font=("Press Start 2P", 16),
            justify=tk.CENTER
        ).pack(pady=(0, 30))

        ttk.Button(
            frame,
            text="1 PLAYER (ARCADE)",
            bootstyle=(SUCCESS, OUTLINE),
            command=self.start_single_player
        ).pack(fill=tk.X, pady=10, ipady=15)

        ttk.Button(
            frame,
            text="2 PLAYERS (VERSUS)",
            bootstyle=(DANGER, OUTLINE),
            command=self.show_versus_config
        ).pack(fill=tk.X, pady=10, ipady=15)

        self.versus_frame = ttk.Frame(frame)

    def start_single_player(self):
        self.window.withdraw()
        QuizApp(self.window)

    def show_versus_config(self):
        # Clear the frame to prevent duplicate widgets
        for widget in self.versus_frame.winfo_children():
            widget.destroy()

        self.versus_frame.pack(fill=tk.X, pady=20)

        self.profiles_data = self.profile_manager.load_profiles()
        self.profiles_list = [p["alias"] for p in self.profiles_data]
        self.alias_to_id = {p["alias"]: p["id"] for p in self.profiles_data}

        ttk.Label(self.versus_frame, text="PLAYER 1:").pack(anchor=tk.W)
        self.p1_cb = ttk.Combobox(self.versus_frame, values=self.profiles_list, state="readonly")
        self.p1_cb.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(self.versus_frame, text="PLAYER 2:").pack(anchor=tk.W)
        self.p2_cb = ttk.Combobox(self.versus_frame, values=self.profiles_list, state="readonly")
        self.p2_cb.pack(fill=tk.X, pady=(0, 20))

        # Cross-validation link
        self.p1_cb.bind("<<ComboboxSelected>>", self.update_p2_options)
        self.p2_cb.bind("<<ComboboxSelected>>", self.update_p1_options)

        ttk.Button(
            self.versus_frame,
            text="START FIGHT",
            bootstyle=WARNING,
            command=self.start_versus
        ).pack(fill=tk.X)

    def update_p2_options(self, event=None):
        # Deselect P1 from the P2 options
        selected_p1 = self.p1_cb.get()
        available = [p for p in self.profiles_list if p != selected_p1]
        self.p2_cb.config(values=available)

    def update_p1_options(self, event=None):
        # Remove the selection of P2 from the P1 options
        selected_p2 = self.p2_cb.get()
        available = [p for p in self.profiles_list if p != selected_p2]
        self.p1_cb.config(values=available)

    def start_versus(self):
        p1_alias = self.p1_cb.get()
        p2_alias = self.p2_cb.get()

        if not p1_alias or not p2_alias or p1_alias == p2_alias:
            return

        p1_id = self.alias_to_id.get(p1_alias)
        p2_id = self.alias_to_id.get(p2_alias)

        self.window.withdraw()
        VersusApp(self.window, p1_alias, p2_alias, p1_id, p2_id)
