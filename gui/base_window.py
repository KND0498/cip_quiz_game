import ttkbootstrap as ttk

from managers.language_manager import LanguageManager


class BaseSecondaryWindow:

    def __init__(self, parent_window, title, geometry):
        self.parent = parent_window
        self.window = ttk.Toplevel(self.parent)
        self.window.title(title)
        self.window.geometry(geometry)
        self.lang = LanguageManager()
        self.window.protocol("WM_DELETE_WINDOW", self.on_closing)

    def go_back(self):
        self.window.destroy()
        self.parent.deiconify()

    def on_closing(self):
        self.go_back()
