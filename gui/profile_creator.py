import tkinter as tk
from tkinter import messagebox
import ttkbootstrap as ttk
from ttkbootstrap.constants import *

from gui.base_window import BaseSecondaryWindow
from managers.profile_manager import ProfileManager
from managers.language_manager import LanguageManager


class ProfileCreator(BaseSecondaryWindow):

    def __init__(self, parent_window):
        lang = LanguageManager()

        super().__init__(
            parent_window=parent_window,
            title=lang.get("title_profile_creator") or "CREADOR DE PERFILES",
            geometry="400x450"
        )
        self.profile_manager = ProfileManager()
        self._build_ui()

    def _build_ui(self):
        frame = ttk.Frame(self.window, padding=30)
        frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(
            frame,
            text=self.lang.get("lbl_new_player") or "NUEVO JUGADOR",
            font=("Press Start 2P", 16)
        ).pack(pady=(0, 30))

        ttk.Label(frame, text=self.lang.get("lbl_real_name") or "NOMBRE REAL:").pack(anchor=tk.W)
        self.name_entry = ttk.Entry(frame)
        self.name_entry.pack(fill=tk.X, pady=(0, 15))

        ttk.Label(frame, text=self.lang.get("lbl_alias") or "ALIAS (MOSTRADO EN JUEGO):").pack(anchor=tk.W)
        self.alias_entry = ttk.Entry(frame)
        self.alias_entry.pack(fill=tk.X, pady=(0, 25))

        ttk.Button(
            frame,
            text=self.lang.get("btn_register") or "REGISTRAR",
            bootstyle=(SUCCESS, OUTLINE),
            command=self.save_profile
        ).pack(fill=tk.X, pady=10, ipady=10)

        ttk.Button(
            frame,
            text=self.lang.get("btn_back") or "VOLVER",
            bootstyle=(DANGER, OUTLINE),
            command=self.go_back
        ).pack(fill=tk.X, pady=10, ipady=10)

    def save_profile(self):
        name = self.name_entry.get().strip()
        alias = self.alias_entry.get().strip()

        if not name or not alias:
            messagebox.showerror(self.lang.get("msg_error"), self.lang.get("msg_fill_fields"))
            return

        try:
            self.profile_manager.save_profile(name, alias)
            messagebox.showinfo(self.lang.get("msg_success"), f"{alias} registrado.")
            self.name_entry.delete(0, tk.END)
            self.alias_entry.delete(0, tk.END)
        except ValueError as e:
            messagebox.showerror(self.lang.get("msg_error"), str(e))