import ctypes
import os
import tkinter as tk

import ttkbootstrap as ttk
from PIL import Image, ImageTk
from ttkbootstrap.constants import *

from managers.audio_manager import AudioManager
from managers.language_manager import LanguageManager


def load_custom_font(font_path):
    """Loads a custom font into the Windows GDI."""
    if os.path.exists(font_path):
        ctypes.windll.gdi32.AddFontResourceExW(font_path, 0x10, 0)
    else:
        print(f"No se encontro la fuente en: {font_path}")


class MainMenu:
    """Main menu interface for the Arcade Quiz application."""

    def __init__(self):
        """Initializes the main menu window, audio, and custom styles."""
        self.lang = LanguageManager()
        self.audio_music = AudioManager()

        self.audio_music.play_music("arcade_bgm.ogg")

        font_path = r"ui\game.ttf"
        load_custom_font(font_path)

        self.window = ttk.Window(themename="vapor")
        self.window.title("MAIN MENU - ARCADE MODE")
        self.window.geometry("600x700")

        style = ttk.Style()
        style.configure(".", font=("Press Start 2P", 10))

        self.title_font = ("Press Start 2P", 32)
        self.btn_font = ("Press Start 2P", 14)
        self.coco_font = ("Press Start 2P", 20)

        style.configure("TButton", font=self.btn_font)

        self._build_ui()
        self.window.mainloop()

    def _build_ui(self):
        """Constructs the main user interface layout."""
        self.main_frame = ttk.Frame(self.window, padding=40)
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        self._build_logo()
        self._build_title()
        self._build_buttons()

    def _build_logo(self):
        """Builds and displays the logo section."""
        logo_frame = ttk.Frame(self.main_frame)
        logo_frame.pack(fill=tk.X, pady=(0, 20))

        try:
            img_path = r"ui\chara.webp"
            img = Image.open(img_path)
            img.thumbnail((150, 150))
            self.mascot_img = ImageTk.PhotoImage(img)

            self.image_label = ttk.Label(logo_frame, image=self.mascot_img)
            self.image_label.pack(side=tk.TOP, pady=5)

        except Exception as e:
            print(f"Fallo al cargar imagen: {e}")
            self.image_label = ttk.Label(
                logo_frame,
                text="[ IMAGEN NO ENCONTRADA ]",
                bootstyle=INVERSE
            )
            self.image_label.pack(side=tk.TOP, pady=5)

        self.brand_label = ttk.Label(
            logo_frame,
            text="Coco Games",
            font=self.coco_font,
            bootstyle=INFO
        )
        self.brand_label.pack(side=tk.TOP)

    def _build_title(self):
        """Builds and displays the main title label."""
        title_label = ttk.Label(
            self.main_frame,
            text=self.lang.get("lbl_title"),
            font=self.title_font,
            bootstyle=PRIMARY,
            justify=tk.CENTER
        )
        title_label.pack(pady=(0, 40))

    def _build_buttons(self):
        """Builds the interactive buttons grid."""
        btn_frame = ttk.Frame(self.main_frame)
        btn_frame.pack(expand=True, fill=tk.BOTH)

        # Set up an even distribution for a 2x2 grid
        btn_frame.columnconfigure(0, weight=1)
        btn_frame.columnconfigure(1, weight=1)
        btn_frame.rowconfigure(0, weight=1)
        btn_frame.rowconfigure(1, weight=1)

        play_text = self.lang.get("btn_play") or "INSERT COIN"
        play_button = ttk.Button(btn_frame, text=play_text, bootstyle=(SUCCESS, OUTLINE), command=self.start_game)
        play_button.grid(row=0, column=0, sticky=tk.NSEW, padx=10, pady=10, ipady=15)
        self._bind_hover_sound(play_button)

        profile_text = self.lang.get("btn_profile") or "NEW PLAYER"
        profile_button = ttk.Button(btn_frame, text=profile_text, bootstyle=(WARNING, OUTLINE),
                                    command=self.open_profile_creator)
        profile_button.grid(row=0, column=1, sticky=tk.NSEW, padx=10, pady=10, ipady=15)
        self._bind_hover_sound(profile_button)

        create_text = self.lang.get("btn_create") or "LEVEL EDITOR"
        create_button = ttk.Button(btn_frame, text=create_text, bootstyle=(INFO, OUTLINE),
                                   command=self.open_question_creator)
        create_button.grid(row=1, column=0, sticky=tk.NSEW, padx=10, pady=10, ipady=15)
        self._bind_hover_sound(create_button)

        settings_text = self.lang.get("btn_settings") or "AJUSTES"
        settings_button = ttk.Button(btn_frame, text=settings_text, bootstyle=(DANGER, OUTLINE),
                                     command=self.open_settings)
        settings_button.grid(row=1, column=1, sticky=tk.NSEW, padx=10, pady=10, ipady=15)
        self._bind_hover_sound(settings_button)

    def _bind_hover_sound(self, widget):
        """Binds a sound effect to the widget hover event."""
        # Bind a cursor input event to play an SFX
        widget.bind("<Enter>", lambda event: self.audio_music.play_sfx("retro_hit.wav"))

    def open_settings(self):
        """Navigates to the settings window."""
        self.window.withdraw()
        from gui.settings_window import SettingsWindow
        SettingsWindow(self.window)

    def open_profile_creator(self):
        """Navigates to the profile creation window."""
        self.window.withdraw()
        from gui.profile_creator import ProfileCreator
        ProfileCreator(self.window)

    def start_game(self):
        """Navigates to the game mode selector."""
        self.window.withdraw()
        from gui.mode_selector import ModeSelector
        ModeSelector(self.window)

    def open_question_creator(self):
        """Navigates to the custom question creator window."""
        self.window.withdraw()
        from gui.question_creator import QuestionCreator
        QuestionCreator(self.window)