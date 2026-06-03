import tkinter as tk
import ttkbootstrap as ttk
from ttkbootstrap.constants import *

from gui.base_window import BaseSecondaryWindow
from managers.attempt_manager import AttemptManager
from managers.question_manager import QuestionManager
from managers.score_manager import ScoreManager
from models.player import Player


class QuizApp(BaseSecondaryWindow):

    def __init__(self, parent_window):
        super().__init__(
            parent_window=parent_window,
            title="QUIZ GAME - ARCADE MODE",
            geometry="600x550"
        )

        self.title_font = ("Press Start 2P", 16)

        self.player = Player("Jugador")
        self.attempt_manager = AttemptManager(3)
        self.question_manager = QuestionManager("data/questions.json")
        self.score_manager = ScoreManager("data/scores.json")

        self.current_question = None

        self.main_frame = ttk.Frame(self.window, padding=30)
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        self._build_ui()
        self.load_question()

    def _build_ui(self):
        self._build_status_bar()
        self._build_question_display()
        self._build_options_buttons()
        self._build_controls()

    def _build_status_bar(self):
        self.status_frame = ttk.Frame(self.main_frame)
        self.status_frame.pack(fill=tk.X, pady=10)

        self.score_label = ttk.Label(
            self.status_frame,
            text="SCORE: 0",
            bootstyle=SUCCESS
        )
        self.score_label.pack(side=tk.LEFT)

        self.attempts_label = ttk.Label(
            self.status_frame,
            text="LIVES: 3",
            bootstyle=DANGER
        )
        self.attempts_label.pack(side=tk.RIGHT)

    def _build_question_display(self):
        self.question_label = ttk.Label(
            self.main_frame,
            text="READY?",
            font=self.title_font,
            wraplength=500,
            justify=tk.CENTER
        )
        self.question_label.pack(pady=40)

    def _build_options_buttons(self):
        self.options_frame = ttk.Frame(self.main_frame)
        self.options_frame.pack(fill=tk.X, pady=10)

        self.option_buttons = []
        for _ in range(4):
            btn = ttk.Button(
                self.options_frame,
                text="",
                bootstyle=(INFO, OUTLINE)
            )
            self.option_buttons.append(btn)

    def _build_controls(self):
        self.btn_back = ttk.Button(
            self.main_frame,
            text="ABORTAR (VOLVER)",
            bootstyle=(WARNING, OUTLINE),
            command=self.go_back
        )
        self.btn_back.pack(side=tk.BOTTOM, pady=20)

    def load_question(self):
        self.current_question = self.question_manager.get_random_question()

        if not self.current_question:
            self.end_game()
            return

        self.question_label.config(
            text=self.current_question.get("question", "QUESTION NOT FOUND")
        )

        for btn in self.option_buttons:
            btn.pack_forget()

        options = self.current_question.get("options", [])

        for index, option in enumerate(options):
            if index < len(self.option_buttons):
                self.option_buttons[index].config(
                    text=option.upper(),
                    state="normal",
                    command=lambda opt=option: self.check_answer(opt)
                )
                self.option_buttons[index].pack(fill=tk.X, pady=5)

    def check_answer(self, selected_option):
        try:
            correct = self.question_manager.check_answer(
                self.current_question,
                selected_option
            )

            if correct:
                self.player.add_score()
            else:
                self.attempt_manager.lose_attempt()

            self.update_ui()

            if not self.attempt_manager.has_attempts_left():
                self.end_game()
                return

            self.load_question()

        except Exception as e:
            print(f"Error check_answer: {e}")

    def update_ui(self):
        score = getattr(self.player, 'score', 0)
        attempts = getattr(self.attempt_manager, 'remaining_attempts', 0)

        self.score_label.config(text=f"SCORE: {score}")
        self.attempts_label.config(text=f"LIVES: {attempts}")

    def end_game(self):
        self.score_manager.save_score(self.player)
        self.question_label.config(text="GAME OVER", bootstyle=DANGER)

        for btn in self.option_buttons:
            btn.pack_forget()