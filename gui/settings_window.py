import tkinter as tk
from tkinter import messagebox

import ttkbootstrap as ttk
from ttkbootstrap.constants import *

from gui.base_window import BaseSecondaryWindow
from managers.language_manager import LanguageManager


class SettingsWindow(BaseSecondaryWindow):

    def __init__(self, parent_window):
        super().__init__(
            parent_window=parent_window,
            title="SETTINGS",
            geometry="400x300"
        )
        self.lang = LanguageManager()
        self._build_ui()

    def _build_ui(self):
        frame = ttk.Frame(self.window, padding=30)
        frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(
            frame,
            text=self.lang.get("btn_settings"),
            font=("Press Start 2P", 16)
        ).pack(pady=(0, 30))

        ttk.Label(frame, text="IDIOMA / LANGUAGE:").pack(anchor=tk.W)

        self.lang_var = tk.StringVar(value=self.lang.current_lang)
        self.lang_cb = ttk.Combobox(
            frame,
            textvariable=self.lang_var,
            values=["es", "en"],
            state="readonly"
        )
        self.lang_cb.pack(fill=tk.X, pady=(0, 20))

        ttk.Button(
            frame,
            text="GUARDAR / SAVE",
            bootstyle=(SUCCESS, OUTLINE),
            command=self.save_settings
        ).pack(fill=tk.X, pady=10)

        ttk.Button(
            frame,
            text="VOLVER / BACK",
            bootstyle=(DANGER, OUTLINE),
            command=self.go_back
        ).pack(fill=tk.X)

    def save_settings(self):
        selected_lang = self.lang_var.get()
        self.lang.save_config(selected_lang)
        messagebox.showinfo("INFO", "Idioma actualizado. Reinicia o recarga la vista para aplicar.")
